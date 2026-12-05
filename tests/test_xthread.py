import json

import pytest

from xthread.text import LIMIT, fits, hashtags, split_thread, weighted_length
from xthread.writer import draft


def test_url_counts_as_23():
    assert weighted_length("see https://example.com/a/very/long/path/that/is/long") == 4 + 23


def test_emoji_counts_double():
    assert weighted_length("🚀") == 2
    assert weighted_length("abc") == 3


def test_split_respects_limit_and_numbers():
    text = " ".join(f"Sentence {i} about Starship and Grok building the future." for i in range(40))
    posts = split_thread(text)
    assert len(posts) > 3
    assert all(fits(p) for p in posts)
    assert posts[0].endswith(f"1/{len(posts)}")


def test_short_text_unchanged():
    assert split_thread("Hello X") == ["Hello X"]


def test_hashtags():
    assert hashtags("Go #Grok and #xAI!") == ["#Grok", "#xAI"]


class Fake:
    def __init__(self, posts):
        self.posts = posts

    def ask(self, prompt, **kw):
        return json.dumps({"posts": self.posts})


def test_draft_splits_overlong_posts():
    out = draft(Fake(["short one", "word " * 120]), "AI", posts=2)
    assert out[0] == "short one" and len(out) >= 3 and all(fits(p) for p in out)


def test_bad_style():
    with pytest.raises(ValueError):
        draft(Fake([]), "x", style="angry")
