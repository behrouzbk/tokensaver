"""Flag long URLs and strip well-known tracking parameters.

URLs over ~80 characters are flagged. Tracking parameters (utm_*, fbclid, gclid,
mc_eid, ref) are removed; other parameters are preserved. URLs inside code blocks
and few-shot examples are left untouched.
"""

from __future__ import annotations

import re
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

from tokensaver.optimizer.base import (
    Edit,
    Risk,
    Suggestion,
    line_number,
    overlaps,
)
from tokensaver.optimizer.fewshot import protected_spans

NAME = "long-urls"
RISK = Risk.REVIEW

_URL_RE = re.compile(r"https?://[^\s\)>\"\']+")

_TRACKING_PARAMS = frozenset({"fbclid", "gclid", "mc_eid", "ref"})


def _is_tracking_param(name: str) -> bool:
    return name in _TRACKING_PARAMS or name.startswith("utm_")


def _strip_tracking(url: str) -> str | None:
    parsed = urlparse(url)
    if not parsed.query:
        return None
    kept = [
        (k, v)
        for k, v in parse_qsl(parsed.query, keep_blank_values=True)
        if not _is_tracking_param(k)
    ]
    new_query = urlencode(kept)
    new_parsed = parsed._replace(query=new_query)
    return urlunparse(new_parsed)


def find(text: str) -> list[Suggestion]:
    fences = protected_spans(text)
    suggestions: list[Suggestion] = []

    for match in _URL_RE.finditer(text):
        url = match.group()
        start, end = match.start(), match.end()
        if overlaps(start, end, fences):
            continue
        if len(url) <= 80:
            continue
        cleaned = _strip_tracking(url)
        if cleaned is None or cleaned == url:
            continue
        suggestions.append(
            Suggestion(
                rule=NAME,
                risk=RISK,
                title="Strip tracking parameters from a long URL",
                reason=(
                    "Tracking parameters (utm_*, fbclid, gclid, mc_eid, ref)"
                    " add tokens without changing meaning."
                ),
                line=line_number(text, start),
                edits=(Edit(start, end, cleaned),),
            )
        )
    return suggestions
