#!/usr/bin/env python3
"""
将 GitHub Skill 完形填空母版一键编译为网页 AI（ChatGPT / DeepSeek / 豆包 / Kimi / Gemini）零门槛即用版。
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
    forms = {
        "A": ("A-犟种对决流-网页即用版.md", "形式 A：犟种对决流（真人 vs 机械 AI）", "form-a-template.md"),
        "B": ("B-双AI互飙流-网页即用版.md", "形式 B：双 AI 互飙流（豆包 vs 销冠 AI）", "form-b-template.md"),
        "C": ("C-无厘头整蛊流-网页即用版.md", "形式 C：无厘头整蛊流（真人 vs 高情商 AI）", "form-c-template.md"),
    }

    for code, (filename, title, ref_file) in forms.items():
        tpl = read_ref(ref_file)
        content = f"""# 熊猫智汇爆款换皮引擎（网页即用隔离版 · {title}）

> **使用方式**：新建空白对话（ChatGPT / DeepSeek / 豆包 / Kimi / Gemini 均可），将本文件**全部内容**复制粘贴发送即可激活。

---

## 核心纪律：改字不改骨（严禁跳步！）
1. **激活即问需求**：首次收到本提示词，不要复述规则，直接回复：“**【{title}】精准换皮引擎已就绪！本模板严格锁死原版结构和说法，只替换核心问题与梗。回复‘出题’（或顺带指定方言/姓氏/想聊的话题），我先给你出 3 组槽位替换方案挑着看。**”
2. **先出 3 组槽位替换表（硬卡点）**：未获用户拍板前，**严禁直接输出完整脚本**！
3. **严格完形填空**：用户拍板后，将新梗精准填入下方母版的 `{{{{ }}}} ` 槽位，**所有未加括号的锁死原句必须最大程度原样保留**，严禁魔改结构、严禁残留旧梗、严禁让客户/豆包大笑捧哏！

---

{tpl}

---

{anti_cringe}
"""
        (OUT / filename).write_text(content.strip() + "\n", encoding="utf-8")

    # 三合一网页版
    tpl_a = read_ref("form-a-template.md")
    tpl_b = read_ref("form-b-template.md")
    tpl_c = read_ref("form-c-template.md")
    all_in_one = f"""# 熊猫智汇爆款换皮引擎（网页三合一总控版 v2.1）

> **使用方式**：新建空白对话，将本文件**全部内容**复制粘贴发送，AI 会弹出 A / B / C 菜单供你选择。
> *提示：若某款网页模型长文本注意力较弱，推荐直接使用同目录下的独立单文件（`A` / `B` / `C` 网页即用版），换皮保真度最高！*

---

## 核心纪律：改字不改骨（严禁跳步！）
1. **启动菜单**：首次收到本提示词，不要复述规则，直接回复：
   > **熊猫智汇爆款换皮引擎（v2.1）已就绪！严格保留参考原版结构与说法，只替换核心问题和梗。请回复编号选择形式：**
   > - **A. 犟种对决流**（真人找茬 vs 0情绪机械 AI，科普+倒背+转接经理闭环）
   > - **B. 双 AI 互飙流**（豆包 vs 方言销冠 AI，两轮答题+方言自曝马甲+加微信）
   > - **C. 无厘头整蛊流**（真人冷面整蛊 vs 高情商 AI，5轮递增+6次高频回拉产品）
   > *（可顺带指定方言、姓氏或特定题材；无要求直接发 A / B / C 即可。）*
2. **严格隔离 + 先出 3 组槽位提案**：选定形式后，**只执行对应母版**，先只输出 3 组 `{{{{ }}}} ` 槽位替换方案表，用户拍板后再严格按母版完形填空成稿。
3. **保真自检**：所有锁死原句不得随意魔改；严禁抄原梗/用陈年烂梗/让客户大笑演托儿；成稿带字幕配色、配音语气和音效标注。

---

{anti_cringe}

---

{tpl_a}

---

{tpl_b}

---

{tpl_c}
"""
    (OUT / "ALL-三合一总控-网页即用版.md").write_text(all_in_one.strip() + "\n", encoding="utf-8")

    web_readme = """# 网页端 AI 零门槛使用指南（v2.1 精准换皮版）

本目录专门给平时直接用网页版 **ChatGPT / DeepSeek / 豆包 / Kimi / Gemini** 的同事准备。

## 为什么这套 v2.1 不会跑偏、不会尬？
因为我们把三条爆款参考的 **70%~80% 原句骨架全部锁死了**，AI 不能自己乱编结构和过渡，只能按完形填空的方式，帮你替换掉里面的**具体问题、梗、回答和方言**！

## 3 步出稿
1. **选文件复制**：
   - 最推荐（最稳）：今天拍哪种，就打开对应的 `A` / `B` / `C` 独立单文件，全选复制粘贴进新对话发送。
   - 想在一个对话里切换：复制 `ALL-三合一总控-网页即用版.md` 发送，再发字母 `A / B / C`。
2. **只挑“槽位表”**：AI 先不会写全稿，只给你看 3 组“准备替换进去的新梗/新问题”。哪组顺眼就选哪组，也能混搭（比如“题1用方案一，题2用方案三”）。
3. **一键填空成稿**：拍板后 AI 自动把新梗无缝填进原版骨架，直接输出带红白字幕、配音语气和音效的拍摄定稿。
"""
    (OUT / "00-网页版使用说明.md").write_text(web_readme.strip() + "\n", encoding="utf-8")
    print("✅ web-prompts/ 编译完成！")


if __name__ == "__main__":
    build()
