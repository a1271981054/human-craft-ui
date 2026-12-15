# 视觉资产必要性评估、风格一致性锁与生成管线（Image-Gen Asset Pipeline）

高级人类设计师克制使用生成式视觉素材：既不会在需要实物渲染或情感主角的地方用几笔简笔画 `<svg>` 敷衍，更不会给极简排版工具、高密度工作台硬塞一只炫酷的 3D 玻璃球凑高级感。

**在调用任何生图模型之前，必须先过两道硬关卡：① 深度分析“这个 UI 到底需不需要这张图”；② 深度分析“素材画风与整屏语言是否 100% 同源”。**

---

## 一、Step 1A：生图必要性深度裁决（4 问准入门，不过全票否决）

每次准备生图前，必须逐条自问并给出明确结论；**任意一项不成立，立刻放弃生图，改用精密排版或矢量**：

1. **信息与情感价值拷问（删掉它页面会不会更好？）**
   - 这张图是否承担了**不可替代的产品实体展示、核心状态隐喻或品牌情感锚点**（例如硬件实体图、宠物/IP 形象、杂志头图、空态情感插画）？
   - 如果它只是“为了显得有科技感而在列表上方摆个会发光的球”，且删掉它之后首屏能立刻多展示 2 条高价值信息、页面显得更冷静克制——**立刻删掉，绝不生图！**
2. **页面拓扑准入规则（拓扑决定图片生死，对照 [2d-spatial-composition.md](./2d-spatial-composition.md)）**
   - **默认禁生图（`0` 张 AI 生成图）**：`T5 高信号实时执行流`（审批/调度台）、`T8 极净发丝线工具台`（Things/控制台/账本）、表单与 B2B 数据表后台。这些界面的高级感来自字号秩序、留白与毫秒级清晰度，任何 3D 摆件都是视觉噪音。
   - **严控按需生图（最多 `1` 个焦点且随时可让位）**：`T1 留白召唤台`（仅在冷启动/空白态或极轻量品牌召唤台出现；若下面已经挂载了待处理审批流，必须评估是否缩成微标或直接撤掉让位给高信号列表）、`T4 非对称 Bento`（全屏只允许 1 张核心主打卡带 3D 破框道具，其余瓷砖用纯矢量/数字）。
   - **高价值优先生图**：`T2 杂志画报编辑流`（真实场景摄影/社论插画）、`T3 单焦点大舞台`（主角卡片实体隐喻/核心设备状态）、`T6/T7`（海报级主视觉/贴纸）以及消费级穿戴硬件、电商/宠物/社交核心模块。
3. **矢量可替代性（Vector Check）**
   - 凡是需要随主题变色、响应 Hover/数字驱动、或尺寸小于 `32px` 的图标、折线、弧表、轨道、分隔纹，一律用代码/精密 SVG（`Tier 1`），绝不用位图生图。
4. **单屏数量熔断**：移动端单屏 AI 生图资产严格控制 `<= 1–2` 枚（常见情况是 `0` 或 `1` 枚主视觉）；Web 单屏核心焦点同样克制，禁止多个卡片各自飘着不同画风的 3D 小物件。

---

## 二、Step 1B：能力探测与素材分流矩阵

确认“必须生图”后，先探测当前运行环境是否具备图像生成能力：
1. **检查 MCP 工具**：查看是否挂载了 `imagegen`（`image_status` / `image_generate`）、`open-pencil`（`generate_image`）或其它生图工具。若存在 `imagegen`，先调 `image_status` 确认已登录的 provider。
2. **检查内置 Subagent**：查看是否有 `image-generator` 等子代理。
3. **若当前环境无生图工具**：改用「精密多层次几何 SVG + 授权实拍照片裁切」，不硬拼简笔画 SVG，也不虚构外部图床链接。

| 维度 | Tier 1：纯代码 / 精密矢量（默认首选） | Tier 2：AI 生图定制素材（通过必要性 4 问后启用） |
|---|---|---|
| **适用范围** | 16–32px 功能图标、折线/面积/进度微图、开放弧表、有机波浪、细网格、品牌纯几何徽标 | 硬件实物渲染、核心品牌 IP / 宠物立体形象、杂志编辑摄影头图、高质感金属/琉璃权益章、细腻平面/版画插画贴纸 |
| **交付规范** | 内联 SVG / 原生 Vector + 主题色变量绑定 | 真透明 `RGBA PNG`（道具贴纸类）或同色温全出血大图（`T2` 摄影头图类） |

---

## 三、Step 1C：风格一致性 5 维锁定协议（杜绝“素材拼贴感”）

生图最容易翻车的地方，是**不管页面是什么气质，Prompt 永远在写“Apple VisionOS 炫彩液态玻璃 3D 球”**。动笔写 Prompt 前，必须先填完以下 **5 维一致性对齐单**，让素材看起来和页面排版出自同一位主创设计师之手：

### 1. 渲染流派与材质语法匹配（严禁默认一套 3D 玻璃打天下）
先锁定整个页面的界面表面语言，再选对应的素材渲染技法：

| 页面整体设计流派 | 唯一匹配的素材渲染风格 | 严禁混入的违和画风 |
|---|---|---|
| **① 瑞士极简 / 编辑排版 / 发丝线工具** *(Notion / Things / 冷静阅读)* | **2D 扁平编辑风 / 极简矢量版画 / 炭笔单色插画**（低噪点、几何块面、零 3D 高光） | 严禁塞入高光拟物 3D、炫彩霓虹玻璃球 |
| **② 温润生活 / 宠物陪伴 / 情绪健康** *(燕麦纸感 / 柔和治愈)* | **亚光磨砂微陶土 / 软硅胶质感**（低镜面反射、大圆角温润倒角、暖柔漫射光）或**水粉手绘贴纸** | 严禁冷冽金属电镀、高反差黑曜石锐边、赛博荧光 |
| **③ 前沿 AI 原生 / 智能硬件 / 空间旗舰** *(晴空极光 / 深海校准)* | **冰透磨砂光学玻璃 / 精密阳极氧化铝硬件**（可控折射、干净边界高光、克制微透） | 严禁粗糙卡通简笔画、杂乱霓虹光斑背景 |
| **④ 消费电商 / 社区种草 / 杂志画报 (`T2`)** | **自然光胶片摄影 / 影棚静物实拍**（真实景深、织物或实物肌理），或按气质调用 [五大视觉艺术导演引擎](./visual-style-engines.md)（`photo-riso-poster` / `make-tape-collage` / `deconstructed-duotone-poster` / `jiuerli-visual-director`） | 严禁塑料感 AI 假 3D 渲染冒充真产品 |
| **⑤ 潮玩活动 / 公共系统 / 强概念平面海报 (`T7`)** | **无黑粗边同色系亚克力轻拟物**、**强结构平涂海报**（`soviet-cold-war-aesthetic`）、**双色九宫格解构**（`deconstructed-duotone-poster`）或明确复古潮玩丝网 | 严禁温吞灰白半透明磨砂，也禁在非海报实拍图上硬盖黑边白底贴纸 |

### 2. 画布亮度极性与材质透光同步（Luminance Polarity）
- **极浅亮画布（如 `#F3F6FC` / `#FAF6F0`）**：素材本体严禁出现大片沉重死黑或深沉吸光大块面（例如全黑曜石大块在极淡白底上会像一颗沉甸甸的秤砣），优先提高材质通透度，以浅冰瓷、奶白玻璃、明快主体色为主，深色仅作极小局部骨架。
- **暗夜深海画布（如 `#0E111B`）**：优先靠边缘轮廓光（Rim Light）、自发光内透与高反差浅色玻璃层与深底拉开分离，防止暗面边缘直接融化消失在黑背景里。

### 3. 色温与 Step 0.5「5 色定妆表」100% 锁定
- 把已锁死的 `Canvas` 氛围底色、`Brand` 主色、`Whisper` 辅助色精确写进 Prompt；
- **显式禁用异色温干扰**：暖纸轴（陶土橙 + 米白）Prompt 必须写明 `NO neon cyan, NO cold indigo, NO electric blue`；冷晴空轴（群青 + 冰蓝白）Prompt 禁止突然冒出暖橘或荧光绿。**素材绝对不允许悄悄引入第 3 个计划外色相。**

### 4. 尺度复杂度匹配与圆角几何呼应
- **按实际展示像素定细节**：在手机上实际只占 `48–80px` 的道具/徽章，主体只能包含 **2–3 个大块面**，严禁生成纤细丝线、密集金属网孔或微文字（缩小时必然糊成脏噪点）；`110–180px` 主舞台物才适合带适度次表面细节。
- **几何语言同步**：页面采用硬朗精密微圆角（`6–10px`）时，素材轮廓与倒角也要利落克制；页面采用大曲率圆润卡片（`20–28px`）时，素材边缘对应采用软润圆角与平滑过渡。

---

## 四、分流派 UI 级资产 Prompt 模板（按上表精确对号选用）

> 所有道具/插画类模板均强制约束：**居中、四边留 `20%` 安全空白、纯单色（`#FFFFFF` 或高反差纯色）孤立平底、无内置文字水印、无地板阴影。**

### 4.1 浅亮冷调 · 冰透光学玻璃 / 精密硬件（适配 AI / 科技浅底）
```text
A single minimalist 3D UI object of [OBJECT], crisp Apple industrial design craft,
high-key luminous frosted pearl glass and translucent ice crystal with subtle [BRAND_HEX] internal tint,
clean smooth bevels matching soft 20px UI corners, soft top-left diffused studio lighting,
NO heavy black or dark obsidian mass, matching bright [CANVAS_HEX] airy light mood,
centered with 22% empty margin on all four sides, completely isolated on flat pure solid #FFFFFF background,
NO ground shadow, NO gradient backdrop, NO text, NO neon extra colors.
```

### 4.2 暖调生活 · 亚光微陶土 / 水粉编辑贴纸（适配宠物 / 健康 / 消费内容）
```text
A single soft matte tactile clay 3D icon [OR editorial gouache spot illustration] of [SUBJECT],
gentle warm ambient diffuse lighting from top-left, smooth low-gloss ceramic surface with subtle paper warmth,
strictly unified color palette using [BRAND_HEX] and soft [SURFACE_HEX] only,
NO cold cyan, NO neon purple, NO metallic chrome glare,
simple clean silhouette readable at 64px mobile size, centered with 22% empty margin,
isolated on flat pure solid #FFFFFF background, NO floor shadow, NO frame, NO text.
```

### 4.3 极简编辑 / 瑞士工具 · 2D 单色版画 / 极简几何线面（适配 T1 极简 / T8 工具）
```text
Minimalist flat editorial ink and risograph spot illustration of [SUBJECT],
clean crisp vector-like organic silhouette, restrained 2-tone palette of [INK_HEX] and soft [BRAND_HEX] tint only,
NO 3D rendering, NO glossy specular highlights, NO gradients, NO heavy shading,
centered composition with generous 25% whitespace margin on flat pure #FFFFFF background, NO text.
```

### 4.4 暗夜深海 · 自发光边光光学构件（适配 `#0E111B` 深色模式）
```text
A single sleek 3D precision object of [OBJECT] designed for dark-mode UI,
anodized dark slate titanium and smoky translucent glass with crisp luminous rim light in [BRAND_HEX] and subtle [WHISPER_HEX],
strong silhouette edge separation on dark canvas, centered with 22% empty margin,
isolated cleanly on flat solid #FFFFFF [or #000000 if native dark matte] background, NO ground shadow, NO text.
```

### 4.5 全出血场景头图（适配 `T2` 杂志流 / `T3` 实拍舞台，无需抠透明）
```text
Editorial natural-light photography of [SCENE], shallow depth of field,
upper 35% clean airy negative space for UI header legibility,
subtle color grading harmonized with [CANVAS_HEX] temperature and [BRAND_HEX] accent,
natural film grain, no text, no logos, aspect ratio [3:4 or 16:9].
```

---

## 五、工具调用、Alpha 透明抠图与“入画布一致性质检”

### 5.1 优先真透明与合规去底
1. **优先原生真透明**：`imagegen` MCP 若 `nanobanana` 可用且支持真透明参数，优先设置 `transparent: true`、`format: "png"`；若生图引擎返回纯白/纯黑实底 JPG/PNG，按第 2 步自动抠图。
2. **禁止全局阈值误伤高光（必须边界洪泛 + 内环镂空）**：
   - 使用 Python `PIL` 从画布四边外围做**边界连通域洪泛（Corner-Seeded Flood Fill）**，将连通背景设为 `alpha = 0`，避免误抠物体内部亮白反光；
   - 若物体存在封闭环（如轨道环、把手内圈），单独识别被包裹且与外围断开的纯白内部连通块并镂空；
   - 通过 `img.getbbox()` 裁出 `6%` 均匀透明边距，并缩放到界面实际显示尺寸的 `2x`（如显示 `100px` 存为 `200–240px`）。

### 5.2 两步质检（Alpha 边缘 + 风格一致性质检）
1. **Alpha 边缘查验**：把去底后 PNG 叠在反色测试底板（亮底图放深底测，暗底图放浅底测）导出 QA 图并用 `read_file` 目检，确保四角 `alpha == 0` 且边缘、环内无白边毛刺。
2. **放进整屏页面后再做一致性质检（关键！）**：
   - 放进真实页面并导出整屏渲染图后，必须问自己（并交给盲测中的 `Visual & Color Critic` 验证）：
     1. 这张图的**质感、反光度、轮廓软硬度**，是否和旁边卡片、字体、图标属于同一个审美世界？
     2. 这张图的**明暗重量与色温**，是否和整屏 `5 色定妆表` 融为一体，没有悄悄带入第 3 种冷暖杂色？
     3. **如果拿掉这张图，只靠字号、留白或轻矢量，界面是不是反而更干净更有用？** 如果是，果断删除图片，不要留恋生图成果！

---

## 六、告别“强贴贴纸感”：透明素材融入 UI 的两大正交范式

很多 AI 生成的“贴纸/3D 小件”虽然扣了透明底，但放进界面后依然像**“生硬强贴在画布上的异物”**（尤其是带粗黑描边 + 粗白边的卡通模切贴纸压在实拍照片或文字旁边）。必须按以下标准落地：

1. **造型与描边准入**：
   - 除非明确处于 `T7` 粗野平面海报赛道，**严禁使用黑粗墨线轮廓 + 厚白边模切贴纸**去搭配真实摄影或现代极简卡片；
   - 优先生成**无黑边、柔雾 3D / 同色系磨砂亚克力轻拟物道具**（共享全屏主辅品牌色与统一左上漫射光感），使其材质天然隶属于卡片本身。
2. **容器接地双方案（严禁无依托乱飘或压图遮字）**：
   - **方案 A · 同色系嵌槽归位 (`Art Niche / PropWell`)**：在卡片固定区域开辟浅同温色微槽（例如全站统一 `rounded-12` 的 `#EBF3FF` 无阴影微槽），将道具置入微槽内与标题列留出 `>= 10–16px` 清晰间隙，微槽严禁加按钮式投影以免被误认为可点击按钮；
   - **方案 B · 卡片安全角位裁切融入 (`Overflow-Hidden Corner Tuck`)**：用于高亮色卡/票券卡（如青柠热榜卡），开启父容器 `overflow: hidden`，让轻拟物道具沿右下安全圆角自然溢边裁切融入容器，左侧标题与副标和道具边缘必须守住 **`>= 12–16px` 纯净安全距**。
3. **实拍写真 100% 零遮挡铁律**：真实人像或线下街拍/夜景摄影区**禁止叠放任何卡通贴纸或 3D 挂件**，只允许轻量半透明信息胶囊（发起人、时间地点）。
4. **合成与光影收口**：
   - **轮廓跟随投影（非方框黑影）**：Web 端用 CSS `filter: drop-shadow(0 12px 18px <同温低透明 Brand/Ink 阴影>)`；OpenPencil/设计稿中在透明 PNG 下层叠加高模糊触地影或依托槽底衬托，绝不对透明物体直接加矩形盒阴影。
   - **同温氛围融合光**：在透明物体背后垫一层极柔和的、来自 `Canvas / Whisper` 同色温的散射光斑，让材质边缘折射环境色而不发灰。
   - **单文件 HTML 内联策略**：将裁剪优化后控制在 `15KB–75KB` 左右的透明 PNG/WebP 转为 Base64 内联写入单文件 HTML，保证离线打开不裂图。
