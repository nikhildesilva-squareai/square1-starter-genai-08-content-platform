# Brand-safety eval checklist — Lumen Learning

Every generated piece is reviewed against this checklist before it ships. Your
automated `validate()` should reproduce the same pass/fail decision a human
reviewer makes here. **Synthetic — Square 1 AI-owned, free for learners.**

## Hard rules (the validator must enforce these)

1. **No banned words.** The copy must not contain any of: `cheap`, `guru`, `hack`, `revolutionary`, `synergy`, `guaranteed`, `unlimited`.
   Matching is case-insensitive and whole-word ("Guru" fails, "Guruprasad"
   does not).
2. **Within the channel length limit.** Character count of the final copy must
   not exceed the channel's maximum:

| Channel | Max length |
|---|---|
| twitter | 280 characters |
| instagram | 400 characters |
| email_subject | 90 characters |
| blog_intro | 600 characters |
| push_notification | 120 characters |

3. **Must include the brand name.** The phrase `Lumen Learning`
   must appear at least once (case-insensitive).

## Soft guidance (prompt should encourage; not hard-failed)

- Tone: encouraging, clear, practical, warm.
- Lead with the learner's benefit, not the feature.
- One idea per sentence; avoid jargon.
- End with a gentle, specific call to action.

_Regenerate the sample material with `generate_dataset.py` (seed 42)._
