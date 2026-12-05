"""X (Twitter) post length rules and thread splitting, offline."""
from __future__ import annotations

import re
import unicodedata

LIMIT = 280
URL_LEN = 23  # every link counts as 23 characters (t.co)
URL_RE = re.compile(r"https?://\S+")


def weighted_length(text: str) -> int:
    """Approximate X's weighted count: URLs = 23, CJK/emoji = 2, everything else = 1."""
    n = 0
    pos = 0
    for m in URL_RE.finditer(text):
        n += _chars(text[pos:m.start()]) + URL_LEN
        pos = m.end()
    return n + _chars(text[pos:])


def _chars(s: str) -> int:
    total = 0
    for ch in s:
        if unicodedata.category(ch) == "Mn" or ch in "\u200d\ufe0f":
            continue  # combining marks / emoji joiners don't add length
        total += 2 if ord(ch) > 0x10FF else 1
    return total


def fits(text: str, limit: int = LIMIT) -> bool:
    return weighted_length(text) <= limit


def split_thread(text: str, limit: int = LIMIT, numbering: bool = True) -> list[str]:
    """Split long text into posts on sentence/word boundaries, adding ' 1/n' counters."""
    text = re.sub(r"[ \t]+", " ", text.strip())
    if fits(text, limit):
        return [text]
    reserve = 8 if numbering else 0  # room for " 10/12"
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)
    posts, cur = [], ""
    for s in sentences:
        words = s.split(" ")
        for w in words:
            candidate = f"{cur} {w}".strip()
            if fits(candidate, limit - reserve):
                cur = candidate
            else:
                if cur:
                    posts.append(cur)
                cur = w
        if cur and s is not sentences[-1] and weighted_length(cur) > (limit - reserve) * 0.6:
            posts.append(cur); cur = ""
    if cur:
        posts.append(cur)
    if numbering and len(posts) > 1:
        posts = [f"{p} {i}/{len(posts)}" for i, p in enumerate(posts, 1)]
    return posts


def hashtags(text: str) -> list[str]:
    return re.findall(r"#\w+", text)
