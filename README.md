# grok-x-thread-writer

Write better posts for X with xAI Grok, **without going over the limit**. It drafts single posts or whole threads in the tone you pick, then checks every post locally against X's counting rules (links count as 23, emoji as 2) and splits anything too long. It only writes drafts and never posts anything.

## Features

- `draft`: Grok writes a post or an N-post thread (`hype`, `builder`, `explainer`, `funny`)
- Local length check that follows X rules: URLs = 23 characters, emoji/CJK = 2
- Over-long posts are split automatically on word boundaries
- `split`: turn any long text into a numbered thread (`1/5`, `2/5` …), offline
- `count`: check a post's length before you publish
- Hashtag limit and a "no made-up facts" instruction in the prompt
- English, Spanish or any other language (`--lang Spanish`)

## Quick start

```bash
git clone https://github.com/lowemalone141-afk/grok-x-thread-writer
cd grok-x-thread-writer
python -m xthread count "Building AI projects with Grok 🚀 https://github.com/lowemalone141-afk"
python -m xthread split my_long_update.txt
export XAI_API_KEY="your-key"
python -m xthread draft "I built a Falcon booster landing game in JavaScript" --style builder --posts 3
```

## Example

```text
$ python -m xthread count "Building AI projects with Grok 🚀 https://github.com/lowemalone141-afk"
57/280 ✅

$ python -m xthread draft "my new EV range estimator" --style builder
--- 1/1  (212/280) ---
Built a small EV range estimator that uses real physics: drag, rolling resistance, cold-battery
losses and HVAC. Move the sliders and watch the range change. Open source, runs in the browser. #EV
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `XAI_API_KEY` | – | Your xAI API key from https://console.x.ai (required for Grok features) |
| `GROK_MODEL` | `grok-4` | Grok model to use |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | API base URL |

## Tests

```bash
pip install -r requirements.txt
pytest
```

All network/API calls are mocked in the tests, so no API key is needed.

## Roadmap

- [ ] Image alt-text suggestions
- [ ] Reply drafting from a pasted post
- [ ] Best-time-to-post hints

## License

MIT © 2026 Lowe Malone
