"""
Core of the content platform. Four pieces, deliberately separated so the
LLM call sits behind ONE function you can mock in tests:

  build_prompt(brief, brand)  -> deterministic prompt strings (no network)
  generate(brief, brand)      -> calls the Anthropic SDK (mock this in tests)
  validate(text, brand)       -> brand-safety gate (no network)
  make_variants(brief, brand, n) -> n distinct on-brand options

The tests define the contract for build_prompt + validate. Implement the stubs.
"""
from __future__ import annotations

import os

# Current model ids ONLY. Never claude-3-*.
DEFAULT_MODEL = "claude-sonnet-4-6"
CHEAP_MODEL = "claude-haiku-4-5-20251001"


def build_prompt(brief: dict, brand: dict) -> dict:
    """Compose the prompt for one brief against the brand guide.

    TODO: return {"system": <str>, "user": <str>} where
      - the system prompt carries the brand voice (brand["voice"]["tone"]) and
        the hard constraints (the channel's max_length, the must_include phrase,
        the banned words);
      - the user prompt carries the brief: channel, topic, audience, notes.
    Build it from `brand`/`brief` — don't hard-code the rules, so it still works
    when the brand guide changes.
    """
    raise NotImplementedError("Implement build_prompt")


def generate(brief: dict, brand: dict, model: str = DEFAULT_MODEL) -> str:
    """Generate copy for one brief by calling the Anthropic SDK.

    TODO:
      - read the API key from the ANTHROPIC_API_KEY env var (never hard-code it)
      - build the prompt with build_prompt(brief, brand)
      - call the Anthropic Messages API with `model` (claude-sonnet-4-6 default)
      - return the generated text

    Keep this the ONLY function that touches the network, so tests can mock it.
    """
    _ = os.environ.get("ANTHROPIC_API_KEY")  # read here; do not commit a key
    raise NotImplementedError("Implement generate")


def validate(text: str, brand: dict) -> list:
    """Brand-safety gate. Return a list of violation strings (empty == clean).

    TODO: check `text` against the brand guide and flag, at minimum:
      - any banned word in brand["banned_words"] (case-insensitive, whole-word)
      - over the channel's character limit in brand["max_length"]
        (pass the channel via the brand guide or text; see the tests)
      - missing the brand["must_include"] phrase (case-insensitive)
    Each violation should be a short human-readable string.
    """
    raise NotImplementedError("Implement validate")


def make_variants(brief: dict, brand: dict, n: int = 3, model: str = DEFAULT_MODEL) -> list:
    """Return `n` distinct on-brand variants for the brief.

    TODO: call generate() n times (or ask for n options in one call), validate
    each, and return them. Use generate() so the network stays mockable.
    """
    raise NotImplementedError("Implement make_variants")
