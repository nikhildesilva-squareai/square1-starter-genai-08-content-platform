"""Contract tests — fail against the starter stubs; make them pass.

No network: build_prompt and validate are pure. generate() is the only
function that calls the LLM, and these tests never call it — when you test
generate()/make_variants() yourself, mock the Anthropic client.
"""
from content import build_prompt, validate


def _brand() -> dict:
    """A tiny brand guide, shaped like dataset/brand_guide.json."""
    return {
        "brand": "Lumen Learning",
        "voice": {"tone": ["encouraging", "clear"], "person": "second person"},
        "banned_words": ["cheap", "guru", "guaranteed"],
        "max_length": {"twitter": 280, "email_subject": 90},
        "must_include": "Lumen Learning",
    }


def _brief() -> dict:
    return {
        "brief_id": "B1",
        "channel": "twitter",
        "topic": "spaced repetition for exam prep",
        "audience": "first-year university students",
        "notes": "keep it upbeat",
    }


def test_validate_flags_banned_word():
    # Contains a banned word ("guru") but is short and on-brand otherwise.
    text = "Become a study guru with Lumen Learning."
    violations = validate(text, {**_brand(), "channel": "twitter"})
    assert any("guru" in v.lower() for v in violations)


def test_validate_flags_over_length():
    # email_subject limit is 90 chars; this is well over and includes the brand.
    long_text = "Lumen Learning " + ("study tips " * 20)
    assert len(long_text) > 90
    violations = validate(long_text, {**_brand(), "channel": "email_subject"})
    assert any("length" in v.lower() or "long" in v.lower() for v in violations)


def test_build_prompt_includes_tone_and_brief():
    prompts = build_prompt(_brief(), _brand())
    blob = (prompts["system"] + " " + prompts["user"]).lower()
    # carries the brand voice...
    assert "encouraging" in blob
    # ...and the brief.
    assert "spaced repetition for exam prep" in blob
    assert "twitter" in blob
