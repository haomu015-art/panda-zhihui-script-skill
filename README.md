# 熊猫智汇 Creative OS V4.0

新版创意生产总控及四套引擎已作为独立目录加入仓库，原 V2.1 保留。

- [V4.0 使用说明](panda-creative-os-v4/README.md)
- [总控 Skill](panda-creative-os-v4/panda-creative-os/SKILL.md)
- [创意广告 Skill](panda-creative-os-v4/panda-ad/SKILL.md)
- [原创剧情 Skill](panda-creative-os-v4/panda-story/SKILL.md)
- [爆款复刻 Skill](panda-creative-os-v4/panda-remix/SKILL.md)
- [热点借势 Skill](panda-creative-os-v4/panda-trend/SKILL.md)
- [测试记录](panda-creative-os-v4/TEST-RESULTS.md)

---

# 🐼 熊猫智汇短视频爆款换皮 Skill (`panda-zhihui-script-skill` v2.1)

本 Skill 专为解决大模型写营销喜剧脚本“**一放开就魔改结构、一自己写就尬**”的问题，采用 **「70%~80% 参考原句锁死 + 仅替换 20%~30% 核心槽位 + Python 双检门禁」** 的工业化换皮架构。

---

## 📁 目录结构

```text
panda-zhihui-script-skill-v2/
├── README.md                              # 全环境使用指南
├── SKILL.md                               # 【总控入口】符合开放 Agent Skills 规范，A/B/C 路由 + 5步换皮闭环
├── references/
│   ├── form-a-template.md                 # 形式 A 逐句锁死完形填空母版（精准还原参考视频结构）
│   ├── form-b-template.md                 # 形式 B 逐句锁死完形填空母版（精准还原豆包互飙原稿）
│   ├── form-c-template.md                 # 形式 C 逐句锁死完形填空母版（精准还原张先生原稿）
│   ├── anti-cringe-rules.md               # 换皮红线、原梗禁用表与拍摄标注规范
│   └── good-cases.md                      # 三大原版参考结构速查存档
├── scripts/
│   ├── lint_script.py                     # 【双检脚本】自动拦截原梗残留/烂梗/托儿大笑 + 校验骨架保真度
│   └── build_web_prompts.py               # 单一事实源编译器：更新模板后一键同步 web-prompts/
└── web-prompts/                           # 【网页 AI 零门槛复制版】ChatGPT / DeepSeek / 豆包 / Kimi 即粘即用
    ├── 00-网页版使用说明.md
    ├── ALL-三合一总控-网页即用版.md
    ├── A-犟种对决流-网页即用版.md
    ├── B-双AI互飙流-网页即用版.md
    └── C-无厘头整蛊流-网页即用版.md
```

---

## 🚀 全环境调用方式

### 1. GitHub + Agent IDE（Claude Code / Cursor / Trae / OpenAI Codex）——【完整自动质检版】
- 将整个目录推送到 GitHub，团队成员拉取后放入对应工具的 Skills 目录（例如 `.claude/skills/panda-zhihui-script-skill/`）。
- 对话中直接输入：“**调用熊猫智汇脚本 skill**” → 选 `A / B / C` → 挑定 3 组槽位替换表 → AI 完形填空成稿并自动运行 `python3 scripts/lint_script.py` 直到 `PASS` → 交付可拍定稿。

### 2. ChatGPT GPTs / Claude Projects / Coze / Dify ——【团队免安装共享版】
- 系统指令（System Prompt）粘贴 `SKILL.md` 全文；
- 知识库（Knowledge）上传 `references/` 下的全部 5 个 `.md` 文件。

### 3. 普通网页聊天框（ChatGPT / DeepSeek / 豆包 / Kimi / Gemini）——【直接复制版】
- 打开 `web-prompts/`，直接全选复制对应形式单文件（`A` / `B` / `C`）或三合一总控文件，粘贴到空白对话发送即可。

---

## 🔧 后续维护
如果团队想微调某句锁死原话，或新增禁用旧梗：
1. 编辑 `references/form-*-template.md` 或 `scripts/lint_script.py`；
2. 运行 `python3 scripts/build_web_prompts.py` 一键同步网页版单文件；
3. 推送 GitHub 即可全员同步。
