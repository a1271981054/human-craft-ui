# human-craft-ui

面向 AI Agent 的 UI 设计与艺术指导规范 Skill（v5.0.1），用于移动端 App、Web 页面、AI Agent 界面、SaaS 控制台以及海报封面的从零设计、改版重构与代码审查。

这套规范把常规设计流程的先后顺序反过来：先做 2D 平面构图发散、确定唯一视觉主角与空间层次，再推导色彩、字号和组件 Token，避免界面默认掉进一维垂直 `flex-col` 白卡堆叠、廉价贴纸装饰、Emoji 图标和僵硬动效的模板套路。

## 核心内容

- **创意自由区与工程底线区分离**
  放开全出血、破屏露边、偏心大留白、有意图的层叠与大尺度字号反差；同时保留不可妥协的工程红线（对比度、最小字号、`>= 44×44px` 点击热区、防非故意文字碰撞、零 Emoji 图标、零纯黑 `#000` 背景）。
- **5 步先构图后系统工作流**
  1. **前置看图硬门禁与 3 方向 2D 发散**：新建页面、新品类或大改版写第一行代码前，必须用浏览器打开美叶、站酷或 Mobbin 截屏并用多模态审图，遇登录墙先暂停请用户在浏览器窗口完成登录，不默默跳过或偷换离线记忆；产出《参考图吸收记录》后再做首屏减法与 3 套异构 2D 构图草案，选用 `G1` 到 `G6` 非垂直空间语法（Z 轴景深三明治、极坐标与气泡聚合、负边距实体叠卡与微倾纸感、极端尺度反差、破边出血与偏心负空间、自由散落游乐场）。
  2. **5 大视觉艺术引擎与容器融入**：覆盖 `photo-riso-poster`、`make-tape-collage`、`deconstructed-duotone-poster`、`soviet-cold-war-aesthetic`、`jiuerli-visual-director`，并规范道具进入 UI 时的槽位与边角裁切方式。
  3. **Token、双色线性图标与签名控件**：根据构图反推表面材质与字阶，统一线宽图标库，要求每屏至少设计 1 到 2 个贴合业务的定制控件。
  4. **交互状态机与流体动效**：覆盖正常、异常、空态、离线、受限、超长溢出 6 种状态，吸收 Emil Kowalski 与 Apple 流体动效规范（强 `ease-out`、`< 300ms`、`:active scale(0.97)`、弹簧手势与可中断过渡）。
  5. **4 到 6 轮多 Agent 盲测收敛**：结合自动化脚本检测与 3 角色盲测（创意视觉、交互人体工学、像素规范），保留创意总监 Round 1 P0 否决关，同时对有意图的艺术重叠做豁免。
- **静态代码审查脚本**
  内置 `scripts/audit_ui_craft.py`（零第三方依赖，Python 3 直接运行），扫描 HTML/CSS/SCSS/JSX/TSX/Vue/Svelte 源码中的常见 AI 模板痕迹（纯黑背景、小于 10px 字号、小字用细字重、数据区缺 `tabular-nums`、固定底栏缺安全区适配、UI 中出现 Emoji、中文标题强叠英文装饰副标、连续标题副标题堆叠、过度圆角描边卡片堆砌）。

## 安装

使用 Agent Skills CLI 安装（推荐）：

```bash
npx skills add a1271981054/human-craft-ui
```

也可以直接克隆到当前用户的共享技能目录：

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/a1271981054/human-craft-ui.git ~/.agents/skills/human-craft-ui
```

或安装到单个项目的技能目录：

```bash
mkdir -p .agents/skills
git clone https://github.com/a1271981054/human-craft-ui.git .agents/skills/human-craft-ui
```

需要支持 `SKILL.md` 规范的 Agent 客户端（如 Antigravity、Codex、Claude Code、OpenCode 等），具体加载目录请以各客户端文档为准。

## 使用方式

在支持 Agent Skills 的客户端中直接指定技能名与任务，例如：

```text
/human-craft-ui 帮我重新设计这个 AI 笔记 App 的首页，打破现在一列白卡的排版，先给 3 个不同方向的 2D 构图草案。
```

```text
用 human-craft-ui 审查当前项目的 src/ 页面，跑一遍 audit_ui_craft.py 并修复发现的视觉与交互问题。
```

单独运行静态代码审查脚本：

```bash
python3 scripts/audit_ui_craft.py path/to/your/src
python3 scripts/audit_ui_craft.py path/to/your/src --json
```

## 目录结构

```text
human-craft-ui/
├── SKILL.md                                    # 技能入口：铁律、5 步主创流程、参考索引
├── scripts/
│   └── audit_ui_craft.py                       # UI 源码静态审查脚本（支持文本与 JSON 输出）
├── references/
│   ├── 2d-spatial-composition.md               # 3 方向构图发散、G1-G6 空间语法与 8 大拓扑
│   ├── tokens-surfaces-and-icons.md            # 创意区与工程底线、4 种材质、字阶与双色线性图标
│   ├── visual-style-engines.md                 # 5 大视觉艺术引擎规格
│   ├── design-engineering-and-motion.md        # Emil Kowalski × Apple 流体动效与微交互工程规范
│   ├── component-ecosystems-distilled.md       # Bencho / Beautiful UI / beUI / AI Elements / Generative Loaders / shadcn/ui 蒸馏规范
│   ├── competitor-multimodal-research.md       # 站酷 / 美叶 / Mobbin / Dribbble / Bencho 调研与看图拆解流程
│   ├── asset-generation-pipeline.md            # 生图必要性评估、PropWell 融入与 Alpha 质检
│   ├── interaction-and-feature-logic.md        # 注意力预算、容器选型、防误触与 6 种运行态
│   ├── multi-agent-ui-review.md                # 4-6 轮多 Agent 盲测验收与艺术重叠豁免协议
│   ├── case-library-mobile.md                  # 移动端多流派版式与工艺参考库
│   ├── case-library-web.md                     # Web / PC 端 10 套标杆原型解剖
│   └── platform-cases-and-systems.md           # meiye.art 多端原型与外部设计系统外链索引
├── LICENSE
└── README.md
```

## 参考来源与说明

本技能整理和吸收了多个公开设计平台与开源项目的实践经验（完整来源列表见 `SKILL.md` 的 `metadata.sources` 字段），包括站酷网、美叶、Mobbin、Dribbble、Bencho、Beautiful UI、beUI、AI Elements、Generative Loaders、shadcn/ui，以及 `emilkowalski/skills`、`photo-riso-poster`、`make-tape-collage`、`deconstructed-duotone-poster`、`soviet-cold-war-aesthetic`、`jiuerli-visual-director` 等开源项目。

本项目为独立整理的工作流规范，与上述平台和项目无官方隶属关系，相关名称及参考作品归各自权利人所有。

## License

[MIT](./LICENSE)
