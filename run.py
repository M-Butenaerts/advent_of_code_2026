"""Run a day's solution.

Usage:
    python run.py 5              # both parts on data/day_05.txt
    python run.py 5 -p 2         # only part 2
    python run.py 5 -e           # use data/day_05_example.txt
    python run.py 5 -i my.txt    # any input file
"""

import argparse
import importlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Run an Advent of Code 2026 solution.")
    ap.add_argument("day", type=int, choices=range(1, 26), metavar="DAY", help="day 1-25")
    ap.add_argument("-p", "--part", type=int, choices=(1, 2), help="run only this part")
    ap.add_argument("-e", "--example", action="store_true", help="use the example input")
    ap.add_argument("-i", "--input", type=Path, help="path to a custom input file")
    args = ap.parse_args()

    name = f"day_{args.day:02d}"
    try:
        module = importlib.import_module(name)
    except ModuleNotFoundError:
        sys.exit(f"src/{name}.py not found.")

    path = args.input or ROOT / "data" / (f"{name}_example.txt" if args.example else f"{name}.txt")
    if not path.exists():
        sys.exit(f"Input file not found: {path}")
    raw = path.read_text()
    if not raw.strip():
        sys.exit(f"Input file is empty: {path}")

    for part in (args.part,) if args.part else (1, 2):
        solve = getattr(module, f"part{part}")
        start = time.perf_counter()
        try:
            answer = solve(module.parse(raw))
        except NotImplementedError:
            print(f"Part {part}: not implemented yet")
            continue
        elapsed = (time.perf_counter() - start) * 1000
        print(f"Part {part}: {answer}  ({elapsed:.1f} ms)")


if __name__ == "__main__":
    main()
