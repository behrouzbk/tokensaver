from tokensaver.optimizer import long_urls
from tokensaver.optimizer.base import Risk


def test_needs_review() -> None:
    assert long_urls.RISK is Risk.REVIEW


_LONG_CLEAN = "https://example.com/page?utm_source=twitter&utm_medium=social&utm_campaign=promo2026"
_LONG_EXPECTED = "https://example.com/page"


def test_strips_all_tracking_params(apply_rule) -> None:
    assert apply_rule(long_urls, _LONG_CLEAN) == _LONG_EXPECTED


def test_keeps_non_tracking_params(apply_rule) -> None:
    url = "https://example.com/search?q=hello&utm_source=google&page=2&fbclid=abc123def456ghi"
    result = apply_rule(long_urls, url)
    assert result == "https://example.com/search?q=hello&page=2"


def test_short_url_untouched(apply_rule) -> None:
    url = "https://example.com?q=test"
    assert apply_rule(long_urls, url) == url


def test_no_query_string_untouched(apply_rule) -> None:
    url = "https://example.com/very/long/path/that/exceeds/eighty/characters/in/total/length/here"
    assert len(url) > 80
    assert apply_rule(long_urls, url) == url


def test_url_inside_code_block_untouched(apply_rule) -> None:
    text = f"```\n{_LONG_CLEAN}\n```"
    assert apply_rule(long_urls, text) == text


def test_url_inside_inline_fences_untouched(apply_rule) -> None:
    text = f"Some text\n```\n{_LONG_CLEAN}\n```\nMore text"
    assert apply_rule(long_urls, text) == text


def test_multiple_urls_only_long_ones_edited(apply_rule) -> None:
    short = "https://example.com/short"
    text = f"First {short} then {_LONG_CLEAN}"
    result = apply_rule(long_urls, text)
    assert short in result
    assert _LONG_EXPECTED in result


def test_utm_variants_stripped(apply_rule) -> None:
    url = "https://example.com/article?utm_content=hero&utm_term=python&id=42&extra=longvalue"
    result = apply_rule(long_urls, url)
    assert result == "https://example.com/article?id=42&extra=longvalue"


def test_ref_param_stripped(apply_rule) -> None:
    url = "https://example.com/docs?ref=reddit&utm_source=newsletter&section=intro&lang=en&v=2"
    result = apply_rule(long_urls, url)
    assert result == "https://example.com/docs?section=intro&lang=en&v=2"


def test_mc_eid_and_gclid_stripped(apply_rule) -> None:
    url = "https://example.com/landing?mc_eid=abc123&gclid=xyz789xyz&plan=pro&year=2026&ref=ads"
    result = apply_rule(long_urls, url)
    assert result == "https://example.com/landing?plan=pro&year=2026"


def test_suggestion_has_correct_line() -> None:
    text = f"line one\nline two\n{_LONG_CLEAN}"
    suggestions = long_urls.find(text)
    assert len(suggestions) == 1
    assert suggestions[0].line == 3
