#!/usr/bin/env python3
"""Build a copy-paste prompt for celebrity-style portrait retouching."""

import argparse

STYLES = {
    "fresh": ("清透氧气", "明亮柔光和轻微逆光", "浅色纯净背景", "高明度低饱和，肤色透亮"),
    "red-carpet": ("红毯闪光", "正面闪光灯，眼神光明显", "深色背景墙，文字虚化", "高对比，珠光质感"),
    "studio-grey": ("影棚高级灰", "侧前方柔光箱加轮廓光", "高级灰纯色影棚背景", "克制色调，暗部扎实"),
    "business": ("商务精英", "均匀影棚光", "影棚或虚化办公室背景", "中性偏冷，白色干净"),
    "film": ("胶片氛围", "午后自然光", "保留生活场景背景", "暖色调，轻微胶片颗粒"),
    "korean": ("韩系清新", "柔焦漫射光", "浅色室内背景", "浅色调，粉嫩自然肤色"),
}

LEVELS = {
    "natural": "自然精修档：保留原场景和服装，只优化光线、皮肤和色彩",
    "celebrity": "明星写真档：重塑影棚光线，清理或更换背景，造型升级为简约高级服装",
    "magazine": "杂志大片档：强造型和强氛围，杂志封面级构图，画面上方留标题区但不生成文字",
}


def build(style: str, level: str) -> str:
    name, light, background, grade = STYLES[style]
    return (
        f"把这张普通照片精修成{name}风格的明星写真。{LEVELS[level]}。"
        "严格保留本人的脸型、五官、发型、眼镜和个人特征，必须一眼认出是本人，不要修成另一个人。"
        f"重塑光线：{light}，眼睛有自然眼神光，阴影干净，人物与背景有轮廓光分离。"
        "皮肤去油光、去瑕疵、均匀肤色，但保留毛孔和真实纹理，禁止塑料脸和蜡像感。"
        f"背景：{background}，景深和噪点与人物一致，无杂物、无路人、无可读文字。"
        f"色彩：{grade}，白平衡正确，白色不溢出。"
        "整理头发、眉毛和衣服褶皱，牙齿只轻微提亮。竖版构图，高清，真实摄影质感。"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--style", choices=sorted(STYLES), default="studio-grey")
    parser.add_argument("--level", choices=sorted(LEVELS), default="celebrity")
    parser.add_argument("--list-styles", action="store_true")
    args = parser.parse_args()

    if args.list_styles:
        for key, (name, *_rest) in STYLES.items():
            print(f"{key}: {name}")
        return 0

    print(build(args.style, args.level))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
