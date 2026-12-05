"""Draft posts and threads with Grok, then enforce X's length rules locally."""
from __future__ import annotations

import json
import re

from .grok import GrokClient
from .text import LIMIT, fits, split_thread, weighted_length

STYLES = {
    "hype": "energetic and exciting, but factual",
    "builder": "like a builder sharing progress: concrete, humble, specific",
    "explainer": "clear and educational, short sentences",
    "funny": "witty and light, no cringe",
}


def draft(client: GrokClient, topic: str, style: str = "builder", posts: int = 1, language: str = "English",
          max_hashtags: int = 2) -> list[str]:
    if style not in STYLES:
        raise ValueError(f"style must be one of {', '.join(STYLES)}")
    prompt = (f"Write {'a single X post' if posts == 1 else f'an X thread of {posts} posts'} about: {topic}\n"
              f"Tone: {STYLES[style]}. Language: {language}. Each post max {LIMIT} characters. "
              f"At most {max_hashtags} hashtags total. No made-up facts or numbers. "
              'Return JSON: {"posts": [str, ...]}')
    raw = client.ask(prompt, system="You are a skilled social media writer.", temperature=0.8)
    m = re.search(r"\{.*\}", raw, re.S)
    items = json.loads(m.group(0))["posts"] if m else [raw.strip()]
    out: list[str] = []
    for p in items:
        p = p.strip()
        out.extend([p] if fits(p) else split_thread(p, numbering=False))
    return out


def report(posts: list[str]) -> str:
    lines = []
    for i, p in enumerate(posts, 1):
        lines.append(f"--- {i}/{len(posts)}  ({weighted_length(p)}/{LIMIT}) ---\n{p}")
    return "\n\n".join(lines)
