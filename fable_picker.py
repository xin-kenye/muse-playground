#!/usr/bin/env python3
"""奶龙寓言抽签器：随机抽一个寓言故事，并尽量不和上次重复。

学习目标（奶龙🐉大王的编程练习）：
- 用 dataclass 组织数据
- 用 argparse 做命令行参数
- 用 JSON 文件保存上一次抽到的故事
- 用 random 做带约束的随机选择
"""

from __future__ import annotations

import argparse
import json
import random
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Fable:
    title: str
    moral: str
    difficulty: int  # 1 简单 / 2 有反转 / 3 留白


FABLES: list[Fable] = [
    Fable("塞翁失马", "好事和坏事会互相转化，别急着下结论。", 2),
    Fable("盲人摸象", "只摸到一部分，就以为看清了全部，是最常见的误会。", 2),
    Fable("庄周梦蝶", "有些问题没有标准答案，留白本身就是答案。", 3),
    Fable("井底之蛙", "世界大不大，在于愿不愿意走出自己的井。", 1),
    Fable("亡羊补牢", "出了问题及时补救，永远不算太晚。", 1),
    Fable("守株待兔", "把偶然当规律，就会错过真正的机会。", 1),
    Fable("刻舟求剑", "情况变了，方法却不变，再努力也找不到。", 2),
    Fable("狐假虎威", "借来的威风，吓得住别人，骗不了自己。", 2),
]

HISTORY_FILE = Path(__file__).with_name(".fable_history.json")


def pick_fable(
    fables: list[Fable],
    last_title: str | None = None,
    min_difficulty: int = 1,
    rng: random.Random | None = None,
) -> Fable:
    """抽一个寓言；有得选时避开上次那个，并满足最低难度。"""
    rng = rng or random.Random()
    pool = [f for f in fables if f.difficulty >= min_difficulty]
    if not pool:
        raise ValueError("没有符合难度要求的寓言")
    fresh = [f for f in pool if f.title != last_title]
    return rng.choice(fresh or pool)


def load_last_title(path: Path = HISTORY_FILE) -> str | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    title = data.get("last_title")
    return title if isinstance(title, str) else None


def save_last_title(title: str, path: Path = HISTORY_FILE) -> None:
    path.write_text(
        json.dumps({"last_title": title}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="奶龙寓言抽签器")
    parser.add_argument(
        "--min-difficulty",
        type=int,
        choices=[1, 2, 3],
        default=1,
        help="最低难度：1 简单，2 有反转，3 留白（默认 1）",
    )
    parser.add_argument("--list", action="store_true", help="列出所有寓言")
    args = parser.parse_args()

    if args.list:
        for fable in FABLES:
            print(f"- 《{fable.title}》（难度 {fable.difficulty}）：{fable.moral}")
        return

    fable = pick_fable(FABLES, load_last_title(), args.min_difficulty)
    save_last_title(fable.title)
    print(f"🐉 奶龙大王抽到了：《{fable.title}》")
    print(f"寓意：{fable.moral}")
    print(f"难度：{'★' * fable.difficulty}")


if __name__ == "__main__":
    main()
