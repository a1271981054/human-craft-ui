# 设计工程、微交互与流畅物理动效规范（Emil Kowalski × Apple Fluid Interfaces · v4.0）

本规范完整蒸馏自 **`https://github.com/emilkowalski/skills`**（涵盖 `emil-design-eng`、`apple-design`、`review-animations`、`learn-taste`）的核心设计工程哲学：**“让软件令人惊艳的，是上千个用户意识不到却全部精准合拍的微细节叠加。”**

---

## 一、动效决策三问（何时该动、何时绝不能动）

写任何一行动画代码前，先过频率与目的审查表：

| 触发频率 | 决策铁律 | 典型案例 |
|---|---|---|
| **100+ 次/天**（快捷键、命令面板、高频搜索切换） | **绝对 `0` 动画** | Raycast 无开关动画，高频键盘动作加动画只会显得迟钝 |
| **几十次/天**（列表穿梭、常规 Hover、频繁切 Tab） | 极度克制或直接移除 | 仅保留极短色值微变或微瞬态，不加复杂位移 |
| **偶发操作**（弹窗、底抽屉、通知吐司、确认流） | 标准流畅过渡 | 明确空间来源与去向，防界面突兀跳变 |
| **低频 / 首次时刻**（引导页、成就庆祝、品牌入口） | 可加入克制愉悦感 | 弹性徽标、轻微阶梯入场（Stagger `30–80ms`） |

**合法动效目的（缺一不可）**：① 空间连贯性（从哪来回哪去）、② 状态明示、③ 直接按压反馈、④ 防止画面生硬闪烁、⑤ 功能演示。仅因“看起来酷”而给高频元素加动画一律禁止。

---

## 二、缓动曲线、时长上限与物理质感硬规则

### 1. 缓动路由与强自定义曲线（严禁 `ease-in` 用于 UI 入场）
- **入场 / 退场** → **`ease-out`**（起步快、响应即时、末尾柔和停稳）；**绝不在 UI 上使用 `ease-in`**（慢起步会让用户感觉卡顿迟缓）。
- **屏内位移 / 形变** → **`ease-in-out`**；**Hover 变色** → **`ease`**；**匀速跑马灯 / 进度条** → **`linear`**。
- **禁用默认弱曲线**，直接采用强特征贝塞尔曲线：
```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);       /* UI 主力强缓出 */
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);   /* 屏内移动与形变 */
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);    /* 类 iOS 抽屉顺滑停稳 */
}
```

### 2. 时长门禁（常规 UI 严控 `< 300ms`，退场快于入场）
| 控件类型 | 标准时长 | 备注 |
|---|---|---|
| 按钮按压反馈 (`:active`) | `100–160ms` | 在 `pointerdown` 瞬间触发，不等 `click` 抬手 |
| Tooltip / 小气泡 | `125–200ms` | 首个延迟防误触，**后续相邻 Tooltip 设为 `0ms` 秒开** |
| 下拉菜单 / Select | `150–250ms` | `180ms` 在体感上远快于 `400ms` |
| Modal / Drawer / Toast（特例） | `200–500ms` | 退场速度应略快于入场（如入 `250ms` / 出 `200ms`） |

### 3. 不可妥协的微观物理细节（Unseen Details）
1. **绝不从 `scale(0)` 放大入场**：现实世界没有从零体积凭空冒出的物体。一律从 **`transform: scale(0.95); opacity: 0`**（`0.90–0.97`）起步。
2. **全站可点按钮按压微缩**：给所有可点按钮加 `.btn:active { transform: scale(0.97); transition: transform 160ms var(--ease-out); }`（微缩范围 `0.95–0.98`），让界面听得见手指。
3. **气泡/下拉菜单必须锚定触发点（Origin-Aware）**：Popover 与 Dropdown 设置 `transform-origin` 指向触发按钮方向（Modal 弹窗居中不受此限）。
4. **微模糊桥接瑕疵（`filter: blur(2px)`）**：两态文字/图标切换略显生硬重叠时，过渡瞬间叠加 `blur(2px)` + `opacity: 0.7`，肉眼会合并成一次丝滑蜕变（严禁大面积 `> 20px` 高开销模糊）。
5. **现代 CSS 入场与 `clip-path` 绝活**：
   - 使用原生 `@starting-style` 替代 React `useEffect` 挂载动画；
   - 使用 **`clip-path: inset(0 100% 0 0)`** 实现零闪烁双层 Tab 选中色无缝滑移、滚动图片揭幕与**非对称长按确认**（按住蓄力 `2s linear` 刻意留出后悔时间，松手取消 `200ms var(--ease-out)` 瞬时弹回）。

---

## 三、Apple Fluid Interfaces 手势、弹簧与性能底线

1. **可中断性高于一切**：凡用户可连续快速触发或中途反悔的交互（Toast、手风琴、抽屉、手势卡片），**必须用 CSS Transitions 或物理弹簧（Springs）**，禁止使用打断后会跳回零点的 `@keyframes`。
2. **弹簧参数规范**：优先采用 Apple 式 `{ type: "spring", duration: 0.4, bounce: 0 }`（默认临界阻尼 `bounce: 0` 无多余晃动）；**仅在轻甩、拖拽松手等自带手势动量时给 `bounce: 0.1–0.3`**。
3. **1:1 跟手与动量投射**：
   - 拖拽立刻调用 `setPointerCapture` 并保留抓点偏移（禁止抓起瞬间跳到中心），锁定单指防多触点跳变；
   - 轻甩解散不死卡距离阈值，兼顾速度（`velocity > 0.11` 即触发）并把松手速度无缝交接给弹簧（`Velocity Handoff`）；
   - 边界使用渐进橡皮筋阻尼 `rubberband(overshoot, dim, 0.55)`，而非撞砖墙式死停；
   - 按指数衰减预测落点 `project(v, 0.998)` 吸附至最近停靠位。
4. **合成器性能与无障碍铁律**：
   - **只动 `transform` 与 `opacity`**（禁止 `transition: all`，禁止动画 `width/height/padding/top`）；
   - 高频拖拽直接写 `el.style.transform`，**禁止高频改写父级 CSS 变量**（会触发整棵子树样式重算）；
   - **触摸设备防粘滞悬停**：Hover 动效必须包在 `@media (hover: hover) and (pointer: fine)` 内；
   - **`prefers-reduced-motion: reduce`**：不是删光所有反馈，而是移除位移缩放动画，保留轻量 `opacity` / 色值提示。

---

## 四、审查表格格式与品味沉淀（Review & Learn-Taste）

### 1. 代码与动效复核输出表（Before / After / Why）
审查前端动效与交互细节时，按单行对照表输出可执行改动：

| 改前 (Before) | 改后 (After) | 原因 (Why) |
|---|---|---|
| `transition: all 300ms` | `transition: transform 180ms var(--ease-out)` | 精确限定 GPU 属性，避开重排与无意属性过渡 |
| `transform: scale(0)` | `transform: scale(0.95); opacity: 0` | 物理世界无零体积凭空闪现，微缩起步更自然 |
| 下拉框使用 `ease-in` | 改用 `cubic-bezier(0.23, 1, 0.32, 1)` | `ease-in` 慢起步显得迟钝，强 `ease-out` 即时响应 |
| 按钮缺 `:active` 态 | 增加 `transform: scale(0.97)` | 瞬时物理按压确认，让界面有实体触感 |
| 气泡 `transform-origin: center` | 绑定触发源方向 `var(--transform-origin)` | 建立触发器与浮层的空间因果关系（Modal 例外居中） |

### 2. Learn-Taste 品味沉淀机制
每当用户在会话中做出明确审美纠偏（例如“不要描边黑框贴纸”“主视觉太小”“太像表单”）、反复微调或直接否决某版方案时，将其抽象为**组件类级别**（而非单页特例）的硬规则，同时记录**用户原意（Why）**；凡能落成自动检测项（字号/间距/热区/禁止项）的，优先写成校验规则而非埋在长段落里。
