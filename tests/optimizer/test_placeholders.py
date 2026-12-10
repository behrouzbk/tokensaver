from tokensaver.optimizer import placeholders
from tokensaver.optimizer.base import Risk


def spans_of(text: str) -> list[str]:
    found = []
    for suggestion in placeholders.find(text):
        assert suggestion.span is not None
        start, end = suggestion.span
        found.append(text[start:end])
    return found


def test_needs_review_and_never_edits() -> None:
    assert placeholders.RISK is Risk.REVIEW
    text = "Dear {customer_name}, your {{order_id}} is <INSERT STATUS> [TODO: confirm]."
    assert all(s.flag_only for s in placeholders.find(text))


def test_flags_braced_placeholders() -> None:
    text = "Hello {name}, your order {order_id} is ready."
    assert spans_of(text) == ["{name}", "{order_id}"]


def test_flags_double_braced_placeholders() -> None:
    text = "Send {{ order_id }} to {{user.name}}."
    assert spans_of(text) == ["{{ order_id }}", "{{user.name}}"]


def test_flags_bracketed_instructions() -> None:
    text = "Explain this: <INSERT CONTEXT HERE>. Also [TODO: add numbers]."
    assert spans_of(text) == ["<INSERT CONTEXT HERE>", "[TODO: add numbers]"]


def test_flags_each_placeholder_once() -> None:
    text = "{{ name }}"
    [suggestion] = placeholders.find(text)
    assert suggestion.span is not None
    start, end = suggestion.span
    assert text[start:end] == "{{ name }}"


def test_reports_the_right_lines() -> None:
    text = "line one\nline two {name}\nline three [TODO]"
    assert [s.line for s in placeholders.find(text)] == [2, 3]


def test_skips_json_objects() -> None:
    text = 'Keep the payload exactly:\n{"a": 1}\n'
    assert placeholders.find(text) == []


def test_skips_json_arrays() -> None:
    text = '[{"name": "x"}]'
    assert placeholders.find(text) == []


def test_skips_code_blocks_and_examples() -> None:
    text = "```\nconst t = {name};\n```\n\nExample 1:\nInput: replace {value}\nOutput: replaced"
    assert placeholders.find(text) == []


def test_skips_lowercase_brackets_and_digits() -> None:
    text = "Use [note] sparingly, <br> is a line break, {1} is a digit."
    assert placeholders.find(text) == []


def test_skips_unclosed_braces() -> None:
    text = "A stray {name without a closing brace."
    assert placeholders.find(text) == []


def test_applies_no_edits(apply_rule) -> None:
    text = "Hello {name}, <INSERT> and [TODO]."
    assert apply_rule(placeholders, text) == text
