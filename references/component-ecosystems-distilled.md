# 组件生态蒸馏手册：Bencho · Beautiful UI · beUI · AI Elements · Generative Loaders · shadcn/ui · Dribbble

本手册把 **Bencho**、**Beautiful UI**、**beUI**、**AI Elements**、**Generative Loaders**、**shadcn/ui** 与 **Dribbble** 的核心工程与审美经验蒸馏为可直接施工的组件规范，用来补齐“站酷网 / 美叶 / Mobbin 看整屏与商业质感”之后的**组件微交互手感、AI Agent 状态流、生成式加载态与基础控件骨架**。

---

## 一、8 大组件与灵感参考源分工矩阵（查谁不迷路）

| 维度 | 核心参考库 | 什么时候去查 | 核心吸收点（不要照搬黑框外壳，只取神韵与状态机） |
|---|---|---|---|
| **整屏视觉 & 中文质感** | 站酷网 (`zcool.com.cn`) + 美叶 (`meiye.art`) | 定整页气氛、中文排版节奏、无描边渐变分层 | 弥散光晕、留白呼吸、中文小字秩序、真实国产 App 顶底栏密度 |
| **线上真实流 & 视觉亮点** | Mobbin (`mobbin.com`) + Dribbble (`dribbble.com`) | Mobbin 查真实发版流程与筛选表单；Dribbble 找表面材质、配色与微动效切入点 | Mobbin 保信息真实与防误触；看 Dribbble 时严禁抄“只有 3 个指标的空壳概念卡”与伪英文装饰 |
| **物理手感与参数化组件** | **Bencho** (`bencho.dev/blocks`, `/finds`, `/sounds`) | 需要让按钮、滑杆、卡片切换、分段控件“按上去有物理质感”时 | 按 **9 种手势动作**与 **14 种动效语言**拆解微交互；将 `Bounce`、`Corner`、`Wake`、`Stroke` 视为可调设计参数 |
| **按钮/菜单微状态切换** | **beUI** (`beui.dev`) | 做下拉菜单展开、按压回弹、点赞/收藏双态、复制成功瞬态、锁/开关 | 基于 Tailwind + Framer Motion / RN Reanimated 的源码直控微动效，动效服务反馈而非拖慢操作 |
| **AI 对话 / 思考 / 进度** | **Beautiful UI** (`beautifului.dev`) | 设计对话气泡、思考链折叠、任务列表、审批干预卡、结构化输出台 | 把 AI 回复拆成 `Thinking`、带引用的流式正文、`Tool Chips / Task Rows`、`Approval / Fine-tune Cards` 与 `Diff/Filter Tables` |
| **AI 产品交互闭环** | **AI Elements** (`ai-sdk.dev/elements`) | 串联完整的 Agent 对话、多步骤工作流画布、人工确认断点 | `Conversation` 自动贴底与回底按钮、`PromptInput` + 多模态 `Attachments`、`Reasoning` 思考自动折起、`Sources`、`Workflow Canvas`、`Confirmation` |
| **文本 / 图片生成式加载** | **Generative Loaders** (`generativeloaders.com`) | AI 正在流式吐字、调用工具或生图等待，拒绝传统枯燥旋转菊花 | `TextLoader` 只动效化新到达文本分片；`InlineLoader` 轻指示思考；`ImageLoader` 模拟扩散显影扫描，带 `aria-live` 与降级 |
| **基础无障碍控件骨架** | **shadcn/ui** (`ui.shadcn.com`) | 搭建标准 `Button`、`Table`、`Dialog`、`Dropdown` 底座与键盘焦点环 | 标准语义结构、完整变体与无障碍分层；拿来做底座后必须套入本项目的 `5 色定妆表` 与圆角/边距 Token |

---

## 二、Bencho (`bencho.dev`) 组件微交互工艺蒸馏

Bencho 的本质是把 UI 当成**“有触感、可调节参数、甚至带声学反馈的精密零件”**。设计移动端或 Web 交互组件时，直接按下面 5 条蒸馏法则校验：

1. **按“用户动作”而非“孤立形状”设计组件**
   - Bencho `/blocks` 与 `/finds` 将组件按 `Hover`、`Press`、`Drag`、`Slide`、`Swipe`、`Type`、`Select`、`Loading` 及 `Magnetic / Morph / Elastic / Refract` 分类；每画一个核心控件，先问清楚它响应哪一类手势（例如高风险动作不轻点即发，改用 `Hold to record / confirm` 长按蓄力条）。
2. **用真实微观力学替代干瘪瞬变**
   - **双向交换（`Asset swap` 模式）**：双卡之间的切换钮（如交换货币/Agent 路由）在点击翻转时允许轻微 **Overshoot 弹性过冲**（`Bounce` 参数控制），且同步校准上下容器共享的 `Corner` 半径与对齐轴。
   - **重迭与堆叠（`Card swap` / `Stacked toast` / `Huddle`）**：多张同主题卡片或通知堆栈，不要竖排铺满全屏，优先用微倾角/纵深层级堆叠（前卡清晰可读、后卡露出 `4–8px` 边缘层次），堆栈通知必须配 `Retry` / `Dismiss` 明确出口；双人协作用轻量头像重迭圆卡 (`Huddle`) 承载。
3. **重塑反人类默认控件**
   - 滑杆调参数不用生硬浏览器原生条，采用 **`Wake slider` 式竖条波浪刻度**：无圆形大滑块，靠细竖线在指针附近弹性隆起并提供精准数字读数与微触觉刻度（`Notch` 节奏）。
4. **控制面板与组件参数化（Tokens + Props 一体）**
   - 参考 Bencho 弹窗规范：任何核心组件都应明确暴露核心可控参数边界，至少锁定 `Fill`（暗/亮面底色）、`Stroke`（有/无边框）、`Corner`（严格对齐系统圆角阶梯）、状态反馈（含 `Loading / Success / Idle`）及可选轻量音效节奏。
5. **高密度用量与分段统计可视化**
   - 多来源上下文或配额展示参考 `Context meter` 范式（单条多色段进度 + 精确分子分母数字 `175.6K / 200K` + 细分类图例），统计卡参考 `Stacked bars`（顶行指标名称 + `Day | Week` 分段胶囊 + 等宽数字总览 + 竖柱悬停提示）。

---

## 三、AI 产品全链路组件规范（Beautiful UI × AI Elements × Generative Loaders 蒸馏）

做 AI 助手、多 Agent 工作台、Copilot 侧栏或生成式创作界面时，禁止再用“用户气泡 + 一段长 Markdown”敷衍，必须按以下 **4 段式信息生命周期** 组织组件：

### 3.1 输入与启动区（`PromptInput` + `Suggestion` + `Attachments`）
- 输入框自适应增高，底部聚合轻量工具槽：模型切换器（`Model Selector`）、多模态附件缩略带移除叉号（`AttachmentPreview / Remove`）、空态快捷触发胶囊（`Suggestion`），右侧提交钮严格同步对话状态（可发送 / 流式中断停止按钮）。

### 3.2 等待与思考过程（`InlineLoader` + `Reasoning` / `Thinking`）
- **思考流自动折起法则（关键）**：模型处于深度推理阶段时，展开轻量灰底或柔色思考流块（带耗时计时器或实时脉冲状态 `InlineLoader`: `orbit / dot-pulse / signal`）；**一旦最终正文开始输出或推理结束，自动折叠成一行紧凑可点击的摘要条**（如 `已思考 6 秒 · 查看推理过程 ⌄`），绝不霸占首屏阅读区。
- **文本与生图加载法则**：
  - 流式吐字：使用 `TextLoader` 思路（`cascade / decode / shimmer`），只对新到达的 token 增量渐显，禁止每次 chunk 到达都重动画整段文字引发视觉闪烁；
  - 图片生成等待：使用 `ImageLoader` 占位框（模拟 `diffusion` 网格显影、`raster` 扫频或 `focus` 逐渐清晰），明确标注当前状态文案（如“正在渲染透视光影…”）而非空白骨架；
  - 无障碍兜底：动态流式区挂载 `aria-live="polite"`，并遵守 `prefers-reduced-motion` 自动切回静止柔和提示。

### 3.3 任务进度、工具调用与人工审批（`Tool / Plan / Task / Approval / Workflow`）
- **中间执行态分层**：单一后台工具调用用紧凑状态芯片/可折叠 `Tool` 行展示（图标 + 工具名 + 输入摘要 + 执行结果）；多步骤研究用 `Plan / Queue / Task Rows` 列表表达已完/进行中/待办三态；复杂多 Agent 编排引入 `Workflow Canvas`（可缩放平移节点、连接线、悬浮状态 Legend `Panel`）。
- **Human-in-the-Loop（关键确认断点）**：涉及删除、发送外部消息、花钱或改配置的高危工具调用，必须弹出清晰的 **`Approval Card / Confirmation`**（源自 Beautiful UI & AI Elements）：简述影响范围 + 允许微调的参数（`Fine-tune`）+ 明确的危险与安全二选一按钮（`取消` vs `确认执行`），禁止静默代点。

### 3.4 可信输出、溯源与浏览导航（`Sources` + `Conversation` + `Structured Cards`）
- 搜索增强/调研结果末尾附带折叠式 **`Sources`** 条（显示引用数角标，点开为带域名与摘要的参考卡片，不把几十条长 URL 糊在正文中）。
- 结构化数据输出优先采用 **`Records / Filter / Diff Tables`** 或 **`CodeBlock / Artifact / Terminal`** 专属容器（带一键复制与代码语言标注），长对话配右下角悬浮 **`ConversationScrollButton`** 一键回到底部最新回复。

---

## 四、基础骨架与微动效落地规范（shadcn/ui × beUI + 双色线性图标工艺）

1. **shadcn/ui 骨架打底，Step 0.5 Token 换肤**
   - 表单、后台表、弹层直接遵循 `shadcn/ui` 的结构分层：
     - **`Button`**：区分 `default`（全屏唯一高对比主动作）、`secondary`、`outline`、`ghost`、`destructive`、`link` 与 `asChild` 多态复用；
     - **`Table / Data Table`**：语义 `Header/Body/Footer`，数值列强制右对齐 + `tabular-nums`，支持筛选栏、排序与分页，严禁把长数据硬塞进圆角小卡片堆砌；
     - **`Dialog / Drawer`**：严格具备 `Header (Title + Description)`、`Scroll Body` 与右对齐 `Footer` 按钮组，保证 Esc 关闭、点击遮罩安全边界与焦点锁定。
2. **beUI 微动效节制三原则**
   - 菜单展开、Tab 切换、收藏点赞、通知堆栈优先采用轻量弹性 spring（短促 `150–260ms` 阻尼回弹）表达确认感；
   - **复制成功 / 状态切换**原地变成微对勾图标 + 文案（`Copied`），避免每次微操作都弹全屏 Toast 打扰视线；
   - **移动端热区硬底线**：哪怕图标只有 `18–20px`，整枚按钮/菜单项/开关物理点击框一律 `>= 44×44px`。
3. **双色线性图标工艺（Duotone Linear Icon System）**
   - 舍弃单色死板细线、过粗笨重色块与 Emoji 图标，优先采用统一栅格的双色线性矢量规范（例如以 `Solar Line Duotone` 路径语法为参照）：
     - **唯一线宽与拐角**：全站锁死单一线宽（常用 **`1.85px`**，辅区 `1.75–1.9px`），`strokeLinecap="round"` + `strokeLinejoin="round"`，`fill="none"`；
     - **主辅双色分工**：主路径（外框轮廓、主体结构）用高对比**品牌深色**（如 `#1D4ED8`），内部点缀、第二轮廓或半透明语义笔触（原始 `opacity=".5"` 路径）用**同温高明度浅色**（如 `#7CB5FF`），双色同构不添第三杂色；
     - **深色背景反色兼容**：进入暗黑/高饱和卡片或胶囊时，通过高明度浅色或纯白/萤光点缀维持图标与底色 `>= 3:1` 清晰轮廓。
