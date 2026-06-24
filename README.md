# AI Content Generation Platform — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Generative AI · Project 8.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

To run the commands below, copy the files into `data/` (`mkdir -p data && cp -r dataset/* data/`) or point the commands straight at `dataset/`.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# AI Content Generation Platform — starter

Starter for Square 1 AI **Generative AI · Project 8**. Generate on-brand, multi-channel content with a brand-safety gate.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...                 # Windows: set ANTHROPIC_API_KEY=...
```

## Get the sample material
Download `brand_guide.json` and `content_briefs.csv` from your project page (Resources → Dataset) into `data/`.

## Your task
Three tests define the contract — they fail until you implement the stubs in `content/core.py`:
```bash
pytest -q
python -m content.cli B1000
```
Pipeline: `build_prompt(brief, brand)` → `generate(brief, brand)` (Anthropic SDK; **the only function that touches the network — mock it in tests**) → `validate(text, brand)` (banned words, channel length limit, must-include) → `make_variants(brief, brand, n)`. Then build the Next.js UI: paste a brief, pick a channel, generate, see variants with their validation status.

## Model & keys
Current model ids only — `claude-sonnet-4-6` (default), `claude-haiku-4-5-20251001` (cheap drafts). **Never** `claude-3-*`. The key comes from `ANTHROPIC_API_KEY` — never commit it.

Full brief, rubric, and references are on your Square 1 project page. MIT licensed.
