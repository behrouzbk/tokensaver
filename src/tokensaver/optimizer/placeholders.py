"""Flag unfilled template placeholders: {name}, {{ name }}, <INSERT ...>, [TODO].

Never edits text: a placeholder is meant to be filled in by a human before the
prompt is sent, so the rule only points at it.
"""

from __future__ import annotations

import re

from tokensaver.optimizer.base import (
    Risk,
    Suggestion,
    line_number,
    overlaps,
    shorten,
)
from tokensaver.optimizer.fewshot import protected_spans
from tokensaver.optimizer.json_minify import json_spans

NAME = "unfilled-placeholders"
RISK = Risk.REVIEW

# Contents must start with an identifier character, so JSON objects such as
# {"a": 1} (which open with a quote) are never flagged. The lookarounds keep
# {{ name }} from also matching as a single-brace placeholder.
_SINGLE = re.compile(r"(?<!\{)\{[ \t]*([A-Za-z_][\w. -]*?)[ \t]*\}(?!\})")
_DOUBLE = re.compile(r"\{\{[ \t]*([A-Za-z_][\w. -]*?)[ \t]*\}\}")
# ALL-CAPS bracketed instructions such as <INSERT CONTEXT HERE> or
# [TODO: add numbers]: a 2+ letter ALL-CAPS keyword followed by anything up
# to the closing bracket.
_ANGLE = re.compile(r"<([A-Z]{2,}[^<>]*)>")
_SQUARE = re.compile(r"\[([A-Z]{2,}[^\]]*)\]")

_PATTERNS = (_DOUBLE, _SINGLE, _ANGLE, _SQUARE)


def find(text: str) -> list[Suggestion]:
    skip = sorted(protected_spans(text) + json_spans(text))
    matches = [match for pattern in _PATTERNS for match in pattern.finditer(text)]
    matches.sort(key=lambda m: (m.start(), -m.end()))

    suggestions: list[Suggestion] = []
    kept: list[tuple[int, int]] = []
    for match in matches:
        start, end = match.span()
        if overlaps(start, end, skip) or overlaps(start, end, kept):
            continue
        kept.append((start, end))
        suggestions.append(
            Suggestion(
                rule=NAME,
                risk=RISK,
                title=f'Unfilled placeholder "{shorten(match.group(0))}"',
                reason=(
                    "Template placeholders left in the prompt cost tokens and "
                    "can confuse the model; fill them in before sending."
                ),
                line=line_number(text, start),
                span=(start, end),
            )
        )
    return suggestions
