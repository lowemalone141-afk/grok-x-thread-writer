"""CLI:
  python -m xthread draft "my new Grok project" --style builder --posts 3
  python -m xthread split notes.txt          # offline: split long text into a numbered thread
  python -m xthread count "Hello https://x.ai"
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .grok import GrokClient, GrokError
from .text import LIMIT, split_thread, weighted_length
from .writer import STYLES, draft, report


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="grok-x-thread-writer")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("draft"); s.add_argument("topic"); s.add_argument("--style", default="builder", choices=list(STYLES))
    s.add_argument("--posts", type=int, default=1); s.add_argument("--lang", default="English")
    s = sub.add_parser("split"); s.add_argument("file")
    s = sub.add_parser("count"); s.add_argument("text")
    a = p.parse_args(argv)
    if a.cmd == "count":
        n = weighted_length(a.text); print(f"{n}/{LIMIT} {'✅' if n <= LIMIT else '❌ too long'}"); return 0
    if a.cmd == "split":
        print(report(split_thread(Path(a.file).read_text(encoding="utf-8")))); return 0
    try:
        print(report(draft(GrokClient(), a.topic, a.style, a.posts, a.lang)))
    except GrokError as e:
        print(f"error: {e}", file=sys.stderr); return 1
    print("\n(Drafts only — nothing is posted. Copy what you like.)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
