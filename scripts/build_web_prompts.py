#!/usr/bin/env python3
"""
将 GitHub Skill 完形填空母版 + 主创改稿偏好一键编译为网页 AI（ChatGPT / DeepSeek / 豆包 / Kimi / Gemini）零门槛即用版。
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "references"
OUT = ROOT / "web-prompts"
OUT.mkdir(exist_ok=True)


def read_ref(name: str) -> str:
    return (REF / name).read_text(encoding="utf-8").strip()


def build():
    anti_cringe = read_ref("anti-cringe-rules.md")
    style_pref = read_ref("style-preferences.md")
    forms = {
        "A": ("A-犟种对决流-网页即用版.md", "形式 A：犟种对决流·完整 7 轮版（真人 vs 机械 AI）", "form-a-template.md"),
        "A2": ("A2-犟种对决流精简版-网页即用版.md", "形式 A2：犟种对决流·精简自然 5 轮版（真人 vs 高仿活人 AI）", "form-a2-template.md"),
        "B": ("B-双AI互飙流-网页即用版.md", "形式 B：双 AI 互飙流（豆包/ChatGPT vs 销冠 AI）", "form-b-template.md"),
        "C": ("C-无厘头整蛊流-网页即用版.md", "形式 C：无厘头整蛊流（真人 vs 高情商 AI）", "form-c-template.md"),
        "D": ("D-高仿活人反差流-网页即用版.md", "形式 D：高仿活人反差流（装傻示弱 + 停顿学霸 + 反向自证）", "form-d-template.md"),
    }

    for code, (filename, title, ref_file) in forms.items():
        tpl = read_ref(ref_file)
        content = f"""# 熊猫智汇爆款换皮引擎（网页即用隔离版 · {title}）

> **使用方式**：新建空白对话（ChatGPT / DeepSeek / 豆包 / Kimi / Gemini 均可），将本文件**全部内容**复制粘贴发送即可激活。

---

## 核心纪律：改字不改骨（严禁跳步！）
1. **激活即问需求**：首次收到本提示词，不要复述规则，直接回复：“**【{title}】精准换皮引擎已就绪！本模板严格锁死原版结构和说法，并已内置主创改稿偏好红线。回复‘出题’（或顺带指定方言/姓氏/想聊的话题），我先给你出 3 组槽位替换方案挑着看。**”
2. **先出 3 组槽位替换表（硬卡点）**：未获用户拍板前，**严禁直接输出完整脚本**！
3. **严格完形填空**：用户拍板后，将新梗精准填入下方母版的 `{{{{ }}}} ` 槽位，**所有未加括号的锁死原句必须最大程度原样保留**，严禁魔改结构、严禁残留旧梗、严禁书面广告词与硬凹冷笑话！

---

{tpl}

---

{style_pref}

---

{anti_cringe}
"""
        (OUT / filename).write_text(content.strip() + "\n", encoding="utf-8")

    # 全形式五合一总控网页版
    tpl_a = read_ref("form-a-template.md")
    tpl_a2 = read_ref("form-a2-template.md")
    tpl_b = read_ref("form-b-template.md")
    tpl_c = read_ref("form-c-template.md")
    tpl_d = read_ref("form-d-template.md")
    all_in_one = f"""# 熊猫智汇爆款换皮引擎（网页全形式总控版 v2.3）

> **使用方式**：新建空白对话，将本文件**全部内容**复制粘贴发送，AI 会弹出 A / A2 / B / C / D 菜单供你选择。
> *提示：若某款网页模型长文本注意力较弱，推荐直接使用同目录下的独立单文件（`A` / `A2` / `B` / `C` / `D` 网页即用版），换皮保真度最高！*

---

## 核心纪律：改字不改骨（严禁跳步！）
1. **启动菜单**：首次收到本提示词，不要复述规则，直接回复：
   > **熊猫智汇爆款换皮引擎（v2.3）已就绪！严格保留参考原版结构与说法，并已内置主创改稿偏好红线。请回复编号选择形式：**
   > - **A. 犟种对决流（完整 7 轮版）**（真人找茬 vs 0情绪机械 AI，科普+心算+数数+倒背+逻辑循环+转接经理闭环）
   > - **A2. 犟种对决流（精简自然 5 轮版）**（拟真活人口语伪装 + 5轮快节奏，破绽开场+科普+复合心算+正倒背+转接经理闭环）
   > - **B. 双 AI 互飙流**（豆包/ChatGPT vs 方言销冠 AI，两轮答题+方言自曝马甲+加微信）
   > - **C. 无厘头整蛊流**（真人冷面整蛊 vs 高情商 AI，地狱级考题/方程心算+5轮递增+6次高频回拉产品）
   > - **D. 高仿活人反差流**（装傻示弱 + 停顿学霸：极端位数卡壳+前10/20位阶梯秒杀+跨界科学大数+自谦学历+反向自证真人）
   > *（可顺带指定方言、姓氏或特定题材；无要求直接发 A / A2 / B / C / D 即可。）*
2. **严格隔离 + 先出 3 组槽位提案**：选定形式后，**只执行对应母版**，先只输出 3 组 `{{{{ }}}} ` 槽位替换方案表，用户拍板后再严格按母版完形填空成稿。
3. **保真自检**：所有锁死原句不得随意魔改；严禁抄原梗/用陈年烂梗/书面广告词/硬凹冷笑话；成稿带字幕配色、配音语气和停顿/音效标注。

---

{style_pref}

---

{anti_cringe}

---

{tpl_a}

---

{tpl_a2}

---

{tpl_b}

---

{tpl_c}

---

{tpl_d}
"""
    (OUT / "ALL-全形式总控-网页即用版.md").write_text(all_in_one.strip() + "\n", encoding="utf-8")

    web_readme = """# 网页端 AI 零门槛使用指南（v2.3 精准换皮版）

本目录专门给平时直接用网页版 **ChatGPT / DeepSeek / 豆包 / Kimi / Gemini** 的同事准备。

## 为什么这套 v2.3 不会跑偏、不会尬？
因为我们不仅把五大爆款参考的 **70%~80% 原句骨架全部锁死了**，还把实战打磨出的**主创改稿偏好**（去书面词、高难递进考题、数学题列方程口播解题、清奇画面感损人梗、拟真毫秒停顿）直接编译进了每一个单文件里！

## 3 步出稿
1. **选文件复制**：
   - 最推荐（最稳）：今天拍哪种，就打开对应的 `A` / `A2` / `B` / `C` / `D` 独立单文件，全选复制粘贴进新对话发送：
     - `A-犟种对决流-网页即用版.md`：经典完整 7 轮（含数数+骂人逻辑循环）
     - `A2-犟种对决流精简版-网页即用版.md`：快节奏 5 轮精简自然口语版（45~60秒高完播）
     - `B-双AI互飙流-网页即用版.md`：豆包/ChatGPT vs 方言销冠 AI 互怼
     - `C-无厘头整蛊流-网页即用版.md`：冷面客户整蛊 + 地狱级考题/方程心算
     - `D-高仿活人反差流-网页即用版.md`：装傻示弱 + 停顿学霸 + 专科自谦 + 反向自证真人
   - 想在一个对话里切换：复制 `ALL-全形式总控-网页即用版.md` 发送，再发字母 `A / A2 / B / C / D`。
2. **只挑“槽位表”**：AI 先不会写全稿，只给你看 3 组“准备替换进去的新梗/新问题”。哪组顺眼就选哪组，也能混搭（比如“题1用方案一，题2用方案三”）。
3. **一键填空成稿**：拍板后 AI 自动把新梗无缝填进原版骨架，直接输出带红白字幕、配音语气和停顿/音效标注的拍摄定稿。
"""
    (OUT / "00-网页版使用说明.md").write_text(web_readme.strip() + "\n", encoding="utf-8")
    print("✅ web-prompts/ 编译完成（已含 A / A2 / B / C / D 及全形式总控版 + 主创改稿偏好）！")


if __name__ == "__main__":
    build()
