# 🐼 熊猫智汇短视频爆款换皮 Skill (`panda-zhihui-script-skill` v2.3)

本 Skill 专为解决大模型写营销喜剧脚本“**一放开就魔改结构、一自己写就尬**”的问题，采用 **「70%~80% 参考原句锁死 + 仅替换 20%~30% 核心槽位 + 主创改稿偏好红线 + Python 双检门禁」** 的工业化换皮架构。

> **v2.3 更新亮点**：
> 1. 新增 **形式 D（高仿活人反差流）**：极端数位主动卡壳示弱 → 前10/20位停顿回忆秒杀 → 跨界科学大数 → 普通学历自谦 → 客户主动问公司 → 拿“想半天”反向自证真人。
> 2. 新增 **`references/style-preferences.md`（主创改稿偏好与高分铁律）**：完整沉淀“不要书面广告词（如‘生动’）、不要硬凹冷笑话、考题要地狱级递进加码（如前50位正倒背）、数学题直接口播列方程解题过程、损人梗要清奇有画面感（如拆火箭卖废铁）”等全部实战经验，并同步编译进所有网页即用版。

---

## 📁 目录结构

```text
panda-zhihui-script-skill-v4/
├── README.md                              # 全环境使用指南
├── SKILL.md                               # 【总控入口】A/A2/B/C/D 五大形式路由 + 5步换皮闭环
├── references/
│   ├── form-a-template.md                 # 形式 A 逐句锁死完形填空母版（完整 7 轮版）
│   ├── form-a2-template.md                # 形式 A2 逐句锁死完形填空母版（精简自然 5 轮版）
│   ├── form-b-template.md                 # 形式 B 逐句锁死完形填空母版（双 AI 互飙流）
│   ├── form-c-template.md                 # 形式 C 逐句锁死完形填空母版（无厘头整蛊流）
│   ├── form-d-template.md                 # 【新增】形式 D 逐句锁死完形填空母版（高仿活人反差流）
│   ├── style-preferences.md               # 【新增】主创改稿偏好与高分铁律（要与不要清单）
│   ├── anti-cringe-rules.md               # 换皮红线、五大原梗禁用表与拍摄标注规范
│   └── good-cases.md                      # 五大原版参考结构与高分改写范例存档
├── scripts/
│   ├── lint_script.py                     # 【双检脚本】拦截原梗/烂梗/书面词/尬笑话 + 校验 A/A2/B/C/D 骨架保真度
│   └── build_web_prompts.py               # 单一事实源编译器：更新模板后一键同步 web-prompts/
└── web-prompts/                           # 【网页 AI 零门槛复制版】ChatGPT / DeepSeek / 豆包 / Kimi / Gemini 即粘即用
    ├── 00-网页版使用说明.md
    ├── ALL-全形式总控-网页即用版.md
    ├── A-犟种对决流-网页即用版.md
    ├── A2-犟种对决流精简版-网页即用版.md
    ├── B-双AI互飙流-网页即用版.md
    ├── C-无厘头整蛊流-网页即用版.md
    └── D-高仿活人反差流-网页即用版.md
```

---

## 🚀 全环境调用方式

### 1. GitHub + Agent IDE（Claude Code / Cursor / Trae / OpenAI Codex）——【完整自动质检版】
- 将整个目录推送到 GitHub，团队成员拉取后放入对应工具的 Skills 目录（例如 `.claude/skills/panda-zhihui-script-skill/`）。
- 对话中直接输入：“**调用熊猫智汇脚本 skill**” → 选 `A / A2 / B / C / D` → 挑定 3 组槽位替换表 → AI 完形填空成稿并自动运行 `python3 scripts/lint_script.py --form <A|A2|B|C|D> --file draft.md` 直到 `PASS` → 交付可拍定稿。

### 2. ChatGPT GPTs / Claude Projects / Coze / Dify ——【团队免安装共享版】
- 系统指令（System Prompt）粘贴 `SKILL.md` 全文；
- 知识库（Knowledge）上传 `references/` 下的全部 8 个 `.md` 文件。

### 3. 普通网页聊天框（ChatGPT / DeepSeek / 豆包 / Kimi / Gemini）——【直接复制版】
- 打开 `web-prompts/`，直接全选复制对应形式单文件（`A` / `A2` / `B` / `C` / `D`）或全形式总控文件，粘贴到空白对话发送即可。

---

## 🔧 后续维护
如果团队想微调某句锁死原话，或新增禁用旧梗/改稿偏好：
1. 编辑 `references/form-*-template.md`、`references/style-preferences.md` 或 `scripts/lint_script.py`；
2. 运行 `python3 scripts/build_web_prompts.py` 一键同步网页版单文件；
3. 推送 GitHub 即可全员同步。
