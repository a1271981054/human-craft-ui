#!/usr/bin/env python3
"""Audit web/UI source files for common AI-slop visual habits vs human-craft UI standards."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

SUPPORTED_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".venv", "__pycache__"}

PURE_BLACK_RE = re.compile(
    r"(?:background(?:-color)?\s*:\s*(?:#000(?:000)?\b|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\))|\bbg-black\b)",
    re.IGNORECASE,
)
ROUNDED_CARD_TAILWIND_RE = re.compile(
    r"\brounded-(?:lg|xl|2xl)\b[^\"'\n]*\bborder\b|\bborder\b[^\"'\n]*\brounded-(?:lg|xl|2xl)\b"
)
ROUNDED_CARD_CSS_RE = re.compile(r"border-radius\s*:\s*(?:8|10|12|16)px[^}]*border\s*:", re.DOTALL)
CRAFT_SIGNAL_RE = re.compile(
    r"(?:backdrop-filter\s*:\s*blur|backdrop-blur|clip-path\s*:|mask-image\s*:|"
    r"overflow-visible|overflow\s*:\s*visible|(?:-mt-|-top-|-right-|-left-)|"
    r"radial-gradient\(|<svg\b[^>]*viewBox)",
    re.IGNORECASE,
)
CUSTOM_SVG_CURVE_RE = re.compile(r"<path\b[^>]*\bd=[\"'][^\"']*[CQSTcqst]", re.IGNORECASE)
DATA_CONTEXT_RE = re.compile(
    r"(?:\bkpi\b|\bdashboard\b|\bmetric\b|\bchart\b|<table\b|\bcountdown\b|\bbalance\b|看板|指标|统计|总览|余额)",
    re.IGNORECASE,
)
TABULAR_NUMS_RE = re.compile(r"(?:tabular-nums|font-variant-numeric\s*:\s*tabular-nums)")
TINY_FONT_RE = re.compile(r"(?:\btext-\[[1-9]px\]|font-size\s*:\s*[1-9]px\b)")
THIN_SMALL_TAILWIND_RE = re.compile(
    r"(?:\bfont-(?:thin|extralight)\b[^\"'\n]*\btext-(?:xs|sm)\b|\btext-(?:xs|sm)\b[^\"'\n]*\bfont-(?:thin|extralight)\b)"
)
FIXED_BOTTOM_RE = re.compile(
    r"(?:\bfixed\b[^\"'\n]*\bbottom-0\b|position\s*:\s*fixed\s*;[^}]*bottom\s*:\s*0)",
    re.IGNORECASE | re.DOTALL,
)
SAFE_AREA_RE = re.compile(r"(?:safe-area-inset-bottom|pb-safe|env\(safe-area)")
EMOJI_UI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
COMMENT_RE = re.compile(r"<!--.*?-->|\{/\*.*?\*/\}|/\*.*?\*/", re.DOTALL)
CJK_HEADING_RE = re.compile(
    r"(?:<h[1-6]\b[^>]*>[^<]*[\u4e00-\u9fff]|text-(?:xl|2xl|3xl|4xl|5xl)[^>]*>[^<]*[\u4e00-\u9fff])"
)
ENGLISH_EYEBROW_TEXT_RE = re.compile(r">\s*([A-Za-z][A-Za-z0-9 &/\-]{2,45})\s*<")
TRACKED_UPPER_RE = re.compile(r"(?:\buppercase\b|\btracking-(?:wide|wider|widest|\[)|letter-spacing\s*:)")
TITLE_SUBTITLE_STACK_RE = re.compile(
    r"<h[1-6]\b[^>]*>[^<]{1,80}</h[1-6]>\s*"
    r"<(?:p|span|div)\b[^>]*?(?:text-(?:slate|gray|zinc|neutral|stone|muted)|subtitle|desc|caption)[^>]*>"
    r"[^<]{4,200}</(?:p|span|div)>",
    re.DOTALL,
)


@dataclass
class Finding:
    """Single UI craft diagnostic finding."""

    severity: str
    code: str
    file: str
    message: str
    suggestion: str


def collect_files(target: Path) -> list[Path]:
    """Return supported UI source files under target path."""
    if target.is_file():
        return [target] if target.suffix.lower() in SUPPORTED_EXTS else []
    files: list[Path] = []
    for path in sorted(target.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTS:
            files.append(path)
    return files


def has_forced_bilingual_decoration(text: str) -> bool:
    """Detect English uppercase/tracked eyebrow subtitles stacked beside Chinese headings."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    for idx, line in enumerate(lines):
        if not CJK_HEADING_RE.search(line):
            continue
        neighbors = lines[max(0, idx - 2) : idx] + lines[idx + 1 : idx + 2]
        for neighbor in neighbors:
            match = ENGLISH_EYEBROW_TEXT_RE.search(neighbor)
            if not match:
                continue
            label = match.group(1).strip()
            is_multiword_or_long = (" " in label and len(label) >= 5) or len(label) >= 6
            if is_multiword_or_long and (TRACKED_UPPER_RE.search(neighbor) or label.isupper()):
                return True
    return False


def audit_file(path: Path, rel_name: str) -> tuple[list[Finding], dict[str, int]]:
    """Inspect a single file for AI-slop tells and craft metrics."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    clean_text = COMMENT_RE.sub("", text)
    findings: list[Finding] = []

    card_boxes = len(ROUNDED_CARD_TAILWIND_RE.findall(text)) + len(ROUNDED_CARD_CSS_RE.findall(text))
    craft_signals = len(CRAFT_SIGNAL_RE.findall(text)) + len(CUSTOM_SVG_CURVE_RE.findall(text))

    if PURE_BLACK_RE.search(text):
        findings.append(
            Finding(
                severity="warn",
                code="PURE_BLACK_BG",
                file=rel_name,
                message="检测到纯黑 #000000 / bg-black 背景。",
                suggestion="常规深色 UI 请改用 6%-12% 亮度深灰（如 #121212 或混入 3%-6% 品牌色相的深灰），并用 5%-12% 白色透明叠加区分海拔层级。",
            )
        )

    if TINY_FONT_RE.search(text):
        findings.append(
            Finding(
                severity="warn",
                code="TINY_FONT_SIZE",
                file=rel_name,
                message="发现小于 10px 的超小字号。",
                suggestion="参照 Apple HIG 最小字号底线：macOS 不低于 10pt，iOS/移动端不低于 11pt，正文维持 14px-17px。",
            )
        )

    if THIN_SMALL_TAILWIND_RE.search(text):
        findings.append(
            Finding(
                severity="warn",
                code="THIN_WEIGHT_SMALL_TEXT",
                file=rel_name,
                message="小字号文本使用了 font-thin / font-extralight。",
                suggestion="小字重仅用于超大展示数字；14px 以下界面文字改用 font-normal (400) 或 font-medium (500)。",
            )
        )

    if DATA_CONTEXT_RE.search(text) and not TABULAR_NUMS_RE.search(text):
        findings.append(
            Finding(
                severity="info",
                code="MISSING_TABULAR_NUMS",
                file=rel_name,
                message="界面包含指标/图表/表格或计时器语境，但未启用 tabular-nums。",
                suggestion="为数字指标和表格列添加 tabular-nums（font-variant-numeric: tabular-nums），防止数值刷新时跳动。",
            )
        )

    if FIXED_BOTTOM_RE.search(text) and not SAFE_AREA_RE.search(text):
        findings.append(
            Finding(
                severity="warn",
                code="MISSING_SAFE_AREA",
                file=rel_name,
                message="检测到贴底固定栏（fixed bottom-0），但未适配底部安全区。",
                suggestion="增加 padding-bottom: env(safe-area-inset-bottom) 或改用悬浮玻璃胶囊 Dock 并保留底部呼吸边距。",
            )
        )

    if path.suffix.lower() not in {".css", ".scss"}:
        emojis = EMOJI_UI_RE.findall(clean_text)
        if emojis:
            sample = "".join(dict.fromkeys(emojis))[:8]
            findings.append(
                Finding(
                    severity="warn",
                    code="EMOJI_AS_ICON",
                    file=rel_name,
                    message=f"检测到将系统 Emoji（{sample}）用于 UI 界面中。",
                    suggestion="移除界面 Emoji，改为风格统一、线宽一致的定制 <svg> 矢量图标（可参考 icons.meiye.art）。",
                )
            )

        if has_forced_bilingual_decoration(clean_text):
            findings.append(
                Finding(
                    severity="warn",
                    code="FORCED_BILINGUAL_DECORATION",
                    file=rel_name,
                    message="检测到中文大标题旁强行叠放了英文全大写/宽字距装饰副标。",
                    suggestion="移除机械翻译的英文装饰小标，中文界面保持纯中文单语层级，避免假双语排版感。",
                )
            )

        title_stacks = len(TITLE_SUBTITLE_STACK_RE.findall(clean_text))
        if title_stacks >= 3:
            findings.append(
                Finding(
                    severity="warn",
                    code="TITLE_SUBTITLE_STACK_OVERUSE",
                    file=rel_name,
                    message=f"文件内连续出现 {title_stacks} 组“大标题 + 灰字副标题”同构堆叠块。",
                    suggestion="打破固定标题副标题三件套：改用核心指标直出、单一标题直入内容或微缩交互界面预览替代冗余说明文字。",
                )
            )

    stats = {"card_boxes": card_boxes, "craft_signals": craft_signals}
    return findings, stats


def audit_target(target: Path) -> dict[str, object]:
    """Run UI craft audit across all collected files and compute aggregate metrics."""
    files = collect_files(target)
    all_findings: list[Finding] = []
    total_cards = 0
    total_craft = 0

    for path in files:
        rel_name = path.name if target.is_file() else str(path.relative_to(target))
        findings, stats = audit_file(path, rel_name)
        all_findings.extend(findings)
        total_cards += stats["card_boxes"]
        total_craft += stats["craft_signals"]

    if total_cards >= 3 and total_craft == 0:
        all_findings.append(
            Finding(
                severity="warn",
                code="BOXIFICATION_OVERLOAD",
                file=str(target),
                message=f"共检测到 {total_cards} 处圆角描边矩形容器，但未见任何高阶视觉手法（毛玻璃、clip-path 异形、负偏移跨层、定制 SVG 曲线或径向光晕）。",
                suggestion="参考 human-craft-ui：取消次要列表的外框（Boxless）、在重点模块加入边界突破角标/接缝跨层锚点、或为悬浮控件加入磨砂玻璃层次。",
            )
        )

    return {
        "target": str(target),
        "files_scanned": len(files),
        "rounded_card_boxes": total_cards,
        "craft_signals": total_craft,
        "findings": [asdict(f) for f in all_findings],
    }


def format_report(result: dict[str, object]) -> str:
    """Format audit result as concise readable text."""
    lines = [
        f"UI Craft Audit: {result['target']}",
        f"Files scanned: {result['files_scanned']} | Rounded-border cards: {result['rounded_card_boxes']} | Craft signals: {result['craft_signals']}",
    ]
    findings = result["findings"]
    if not findings:
        lines.append("PASS: No common AI-slop issues detected.")
        return "\n".join(lines)

    lines.append(f"Findings ({len(findings)}):")
    for item in findings:
        lines.append(f"  [{item['severity'].upper()}] {item['code']} ({item['file']}): {item['message']}")
        lines.append(f"    -> {item['suggestion']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = argparse.ArgumentParser(description="Audit UI source code for AI-slop defaults vs human-craft rules.")
    parser.add_argument("target", type=Path, help="File or directory to audit")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of text")
    args = parser.parse_args(argv)

    if not args.target.exists():
        print(f"Error: target does not exist: {args.target}", file=sys.stderr)
        return 2

    result = audit_target(args.target)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_report(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
