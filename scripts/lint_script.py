#!/usr/bin/env python3
"""
熊猫智汇短视频脚本自动化双检质检器 (v2.1: 去尬防抄袭 + 骨架保真度校验)
确保脚本既不照抄原梗/不尬，又不擅自魔改参考原版的经典结构和说法。

用法:
  python3 scripts/lint_script.py --form A --file draft.md
  python3 scripts/lint_script.py --form B --file draft.md
  python3 scripts/lint_script.py --form C --file draft.md
"""

import argparse
import re
import sys
from pathlib import Path

# 1. 严禁照抄三大参考原梗清单
BANNED_BENCHMARK_MEMES = [
    # 形式 A 原梗
    "重疾险", "黄焖鸡", "卤蛋", "9999", "8888", "皱眉头", "青花瓷", "天青色", "2372", "梦游",
    # 形式 B 原梗
    "掉水里", "防溺水", "彩礼", "吴彦祖", "高德导航", "狗掀门帘", "癞蛤蟆打哈欠", "骂街锦标赛",
    # 形式 C 原梗
    "出师表", "宫廷玉液酒", "豹纹睡衣", "曹操", "中国人能飞", "保温杯", "枸杞", "八百标兵"
]

# 2. 严禁陈年烂梗清单
BANNED_STALE_MEMES = [
    "秦始皇", "天王盖地虎", "宝塔镇河妖", "疯狂星期四",
    "V我50", "v我50", "挖掘机", "蓝瘦香菇", "大将军"
]

# 3. 严禁 AI 味尬词与虚假资料名
BANNED_CRINGE_PHRASES = [
    "指南", "避坑攻略", "防社死", "全开攻略", "秘籍", "手册",
    "死道友不死贫道", "赢麻了", "格局打开", "大风刮来的"
]

# 4. 客户/豆包端严禁出现的“演托儿大笑/捧哏”词
CUSTOMER_SHILL_PATTERNS = [
    r"哈哈+", r"嘿嘿+", r"笑死", r"太逗了", r"你咋还接上了", r"说得太对了"
]

# 5. 产品回拉匹配模式
PULLBACK_PATTERNS = [
    r"聊聊产品", r"介绍.*产品", r"介绍.*方案", r"这套方案", r"咱们.*方案",
    r"加个?微信", r"微信号", r"产品资料", r"实际对话案例", r"智能客服",
    r"获客方案", r"聊.*正事"
]

# 6. 三大形式骨架保真锚点（确保模型按“改字不改骨”执行，没有把原版结构魔改掉）
SKELETON_ANCHORS = {
    "A": [
        ("开场否认咨询", r"没有咨询过|没咨询过"),
        ("后台记录破绽", r"后台有记录|停留了"),
        ("真假客服试探", r"真人还是\s*AI|真人客服"),
        ("时间通货膨胀吐槽", r"通货膨胀|时间宝贵"),
        ("倒着来测试", r"倒着"),
        ("文明服务/逻辑陷阱", r"文明服务|骂我"),
        ("转接值班经理闭环", r"值班经理|转接.*经理|值班主管"),
    ],
    "B": [
        ("推销被拒软磨硬泡", r"别急着拒|随时删了我|交个朋友"),
        ("真假试探原句", r"你先别扯产品|真人还是\s*AI"),
        ("第二题过渡原句", r"再问你个新的|太有发言权了"),
        ("方言质疑原句", r"确定你不是\s*AI"),
        ("豆包自曝马甲", r"没提豆包|把马甲抖出来|豆包.*不认识"),
        ("吵完拉客原句", r"不服咱拿本事说话|吵半天还惦记加我微信"),
        ("服软收尾原句", r"敢不敢加|算服你了.*我加"),
    ],
    "C": [
        ("礼貌开场原句", r"熊猫智汇的工作人员|后台看到您在平台上"),
        ("真假否认原句", r"当然不是哈|要是机器人就好了"),
        ("喊停原句", r"不需要真的"),
        ("怪癖二次逼问原句", r"我就.*喜欢|实用才是硬道理"),
        ("穿越自嘲原句", r"不能穿越|脚踏实地聊聊"),
        ("对暗号原句", r"不像.*中国人|对个暗号"),
        ("强势收口原句", r"您要是准备好了|好好介绍介绍"),
    ],
}

# 角色行匹配
AI_SPEAKER_RE = re.compile(r"^\s*[-*]?\s*\*{0,2}(?:AI|主管|经理|客服|销冠)(?:[（(][^）)]*[）)])?\*{0,2}\s*[：:]\s*(.+)$", re.IGNORECASE)
HUMAN_SPEAKER_RE = re.compile(r"^\s*[-*]?\s*\*{0,2}(?:客户|真人|人|豆包|[张李王刘陈赵周吴郑孙]先生|用户)(?:[（(][^）)]*[）)])?\*{0,2}\s*[：:]\s*(.+)$")


def parse_lines(text: str):
    ai_lines = []
    human_lines = []
    all_dialogue = []
    for idx, raw in enumerate(text.splitlines(), 1):
        m_ai = AI_SPEAKER_RE.match(raw)
        if m_ai:
            content = m_ai.group(1).strip()
            ai_lines.append((idx, content, raw))
            all_dialogue.append((idx, "AI", content, raw))
            continue
        m_hu = HUMAN_SPEAKER_RE.match(raw)
        if m_hu:
            content = m_hu.group(1).strip()
            human_lines.append((idx, content, raw))
            all_dialogue.append((idx, "HUMAN", content, raw))
    return ai_lines, human_lines, all_dialogue


def count_pullbacks(ai_lines):
    count = 0
    matched_lines = []
    for idx, content, _ in ai_lines:
        if any(re.search(pat, content) for pat in PULLBACK_PATTERNS):
            count += 1
            matched_lines.append(idx)
    return count, matched_lines


def lint(text: str, form: str, allow_list=None):
    allow_set = set(w.strip() for w in (allow_list or []) if w.strip())
    errors = []
    warnings = []

    ai_lines, human_lines, all_dialogue = parse_lines(text)
    dialogue_text = "\n".join(c for _, _, c, _ in all_dialogue)

    # 0. 未替换槽位残留检查
    leftover_slots = re.findall(r"\{\{[^}]+\}\}", text)
    if leftover_slots:
        errors.append(f"[未填槽位] 检测到 {len(leftover_slots)} 处未替换的模板占位符：{leftover_slots[:3]}")

    # 1. 基础对话识别检查
    if len(all_dialogue) < 10:
        errors.append(f"[结构] 识别到的有效对话仅 {len(all_dialogue)} 句（至少需 10 句以上），请检查是否按“AI：/人：/客户：/豆包：”格式输出。")

    # 2. 严禁照抄参考原梗
    for word in BANNED_BENCHMARK_MEMES:
        if word in allow_set:
            continue
        if word in text:
            errors.append(f"[抄袭原梗] 检测到参考原梗“{word}”，请更换为全新原创内容！")

    # 3. 严禁陈年烂梗
    for word in BANNED_STALE_MEMES:
        if word in allow_set:
            continue
        if word in text:
            errors.append(f"[陈年烂梗] 检测到禁用老梗“{word}”，请替换为更有当下生活感的原创梗！")

    # 4. 严禁 AI 味尬词
    for word in BANNED_CRINGE_PHRASES:
        if word in allow_set:
            continue
        if word in text:
            errors.append(f"[去尬红线] 检测到尬词/虚假资料名“{word}”，严禁说教和瞎编攻略名！")

    # 5. 客户/豆包演托儿大笑检查
    for idx, content, _ in human_lines:
        for pat in CUSTOMER_SHILL_PATTERNS:
            if re.search(pat, content):
                errors.append(f"[对手戏崩塌] 第 {idx} 行客户/豆包出现捧哏大笑词（匹配 `{pat}`）：“{content[:30]}...”。必须保持原版冷面/较真/抬杠感！")

    # 6. 品牌名露出与错字检查
    brand_count = text.count("熊猫智汇")
    if brand_count == 0:
        errors.append("[品牌缺失] 全篇未出现品牌名“熊猫智汇”！")
    if "熊猫智慧" in text:
        errors.append("[品牌错字] 检测到错别字“熊猫智慧”，必须统一写为“熊猫智汇”！")

    # 7. 骨架保真度检查（核心升级：确保改字不改骨）
    anchors = SKELETON_ANCHORS[form]
    hit_anchors = []
    missing_anchors = []
    for name, pat in anchors:
        if re.search(pat, text):
            hit_anchors.append(name)
        else:
            missing_anchors.append(name)

    min_hits = len(anchors) - 1  # 最多允许1处微调，否则判定骨架偏离
    if len(hit_anchors) < min_hits:
        errors.append(
            f"[骨架偏离] 形式 {form} 仅保留了 {len(hit_anchors)}/{len(anchors)} 处锁死原句骨架（最低要求 {min_hits} 处）。"
            f"缺失环节：{missing_anchors}。请严格按完形填空母版保留原版说法，不要擅自魔改结构！"
        )

    # 8. 配音/字幕/音效标注检查
    has_annotation = any(k in text for k in ["红字", "白字", "语气", "音效", "黑屏"])
    if not has_annotation:
        warnings.append("[制作标注] 未检测到明显的字幕双色、配音语气或音效标注，建议补全以便直接拍摄。")

    # 9. 分形式硬指标校验
    pullback_count, pullback_lines = count_pullbacks(ai_lines)

    if form == "A":
        if brand_count < 4:
            errors.append(f"[形式A-品牌露出不足] “熊猫智汇”仅出现 {brand_count} 次（至少需 4 次）。")
        if pullback_count < 5:
            errors.append(f"[形式A-机械回拉不足] AI 机械回拉仅 {pullback_count} 次（至少需 5 次）。")
        if "凌晨" in text:
            errors.append("[形式A-抽象时间] 检测到“凌晨”，请将浏览时间改为正常白天/傍晚时段！")

    elif form == "B":
        wechat_count = len(re.findall(r"加个?微信|微信号", dialogue_text))
        if wechat_count < 4:
            errors.append(f"[形式B-加微信不足] 全篇“加微信”仅出现 {wechat_count} 次（原版结构需至少 4 次）。")
        if "豆包" not in text:
            errors.append("[形式B-缺少豆包] 形式B必须包含豆包对手戏及自曝马甲反转！")

    elif form == "C":
        if pullback_count < 5:
            errors.append(f"[形式C-高频回拉不足] AI 回拉产品仅 {pullback_count} 次（原版结构需 5~6 次！当前行号：{pullback_lines}）。")
        if len(all_dialogue) < 18:
            errors.append(f"[形式C-轮次单薄] 有效对话仅 {len(all_dialogue)} 句（原版完整结构需 18 句以上）。")
        if ai_lines:
            last_ai = ai_lines[-1][1]
            if any(k in last_ai for k in ["不敢接", "算了", "挂了", "不打扰"]):
                errors.append(f"[形式C-人设认怂] AI 最后一句认怂（“{last_ai}”），必须强势收口！")

    return {
        "status": "PASS" if not errors else "FAIL",
        "form": form,
        "dialogue_turns": len(all_dialogue),
        "brand_count": brand_count,
        "pullback_count": pullback_count,
        "skeleton_score": f"{len(hit_anchors)}/{len(anchors)}",
        "errors": errors,
        "warnings": warnings,
    }


def main():
    parser = argparse.ArgumentParser(description="熊猫智汇短视频脚本自动化双检质检器（去尬 + 骨架保真）")
    parser.add_argument("--form", required=True, choices=["A", "B", "C", "a", "b", "c"], help="脚本形式：A / B / C")
    parser.add_argument("--file", required=True, help="待检脚本文件路径（.md / .txt）")
    parser.add_argument("--allow", default="", help="允许放行的用户指定关键词，逗号分隔")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"ERROR: 找不到文件 {file_path}", file=sys.stderr)
        sys.exit(2)

    text = file_path.read_text(encoding="utf-8")
    allow_list = [w.strip() for w in args.allow.split(",") if w.strip()]
    res = lint(text, args.form.upper(), allow_list)

    print("=" * 68)
    print(
        f"质检结果: [{res['status']}] | 形式: {res['form']} | 骨架保真: {res['skeleton_score']} "
        f"| 轮次: {res['dialogue_turns']} | 品牌: {res['brand_count']} | 回拉: {res['pullback_count']}"
    )
    print("=" * 68)

    if res["errors"]:
        print("❌ 发现以下不合规项（必须修改并重跑至 PASS）：")
        for i, e in enumerate(res["errors"], 1):
            print(f"  {i}. {e}")
    else:
        print("✅ 去尬防抄袭 + 骨架保真度双检全部通过！可以直接交付可拍定稿。")

    if res["warnings"]:
        print("\n⚠️ 优化建议（非阻断）：")
        for i, w in enumerate(res["warnings"], 1):
            print(f"  {i}. {w}")

    sys.exit(0 if res["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
