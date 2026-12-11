<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/behrouzbk/tokensaver@main/assets/logo-dark.svg">
    <img alt="tokensaver" src="https://cdn.jsdelivr.net/gh/behrouzbk/tokensaver@main/assets/logo-light.svg" height="56">
  </picture>
</h1>

**Same prompt, different bill: tokensaver shows what your prompt costs on 20 models, in any language, and exactly which changes make it cheaper.**

[![CI](https://github.com/behrouzbk/tokensaver/actions/workflows/ci.yml/badge.svg)](https://github.com/behrouzbk/tokensaver/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/prompt-tokensaver.svg)](https://pypi.org/project/prompt-tokensaver/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/behrouzbk/tokensaver/blob/main/LICENSE)
[![Good first issues](https://img.shields.io/github/issues/behrouzbk/tokensaver/good%20first%20issue?label=good%20first%20issues&color=7057ff)](https://github.com/behrouzbk/tokensaver/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)

<a href="https://github.com/behrouzbk/tokensaver/tree/main/examples/calibration">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/behrouzbk/tokensaver@main/assets/language-tax-dark.svg">
    <img alt="Tokens per GPT-4o token for the same prompt in 12 languages: Claude uses up to 3.9x (Punjabi), Gemini stays between 0.8x and 1.25x" src="https://cdn.jsdelivr.net/gh/behrouzbk/tokensaver@main/assets/language-tax-light.svg">
  </picture>
</a>

The same support-bot system prompt is 393 tokens in English and 2,565 in Punjabi on Claude
Sonnet 5.5, counted with Anthropic's own token counter: 6.5× the cost for the same text. On
Gemini 3.8 Flash it is 286 and 717. The same prompt can cost very different amounts
depending on the language and the provider, and tokensaver shows you how much before you
pay for it.

### Try it in 30 seconds

```bash
pip install prompt-tokensaver
tokensaver compare "ਮੇਰਾ ਆਰਡਰ ਕਿੱਥੇ ਹੈ?" --models gpt-4o,claude-sonnet-5-5,gemini-3.8-flash
```

```text
| Model             | Provider  | Tokens | Count     |    $/call | $/1k calls |
|-------------------+-----------+--------+-----------+-----------+------------|
| gemini-3.8-flash  | Google    |    ~13 | estimated |  $0.00001 |   $0.00975 |
| gpt-4o            | OpenAI    |     12 | exact     |  $0.00003 |    $0.0300 |
| claude-sonnet-5-5 | Anthropic |    ~47 | estimated | $0.000094 |    $0.0940 |
```

**Measured, not guessed.** Claude and Gemini estimates are calibrated against Anthropic's
and Google's own token counters ([calibration](https://github.com/behrouzbk/tokensaver/tree/main/examples/calibration)),
and the optimized example prompt passes the same 45 behaviour tests on a real model as the
original ([behaviour test](https://github.com/behrouzbk/tokensaver/tree/main/examples/behaviour-test)).

Most token counters stop at a number. tokensaver tells you **what to change**: every
suggestion comes with a reason, the tokens it saves, and what that is worth in dollars.
It runs 100% offline. Your prompt never leaves your machine.

![tokensaver optimize: each suggestion with its token and dollar savings, a diff, and the total](https://cdn.jsdelivr.net/gh/behrouzbk/tokensaver@main/assets/demo.svg)

## 🌍 Works in every language

**tokensaver works with prompts in any language and any script.** Token counting, cost
comparison, JSON minification, whitespace cleanup and duplicate detection are
**tested in CI on 55 languages** on every commit
([see the test](https://github.com/behrouzbk/tokensaver/blob/main/tests/test_languages.py)):

Arabic · Bengali · Bulgarian · Burmese (Myanmar) · Chinese (Simplified) · Chinese
(Traditional, Hong Kong) · Chinese (Traditional, Macau) · Chinese (Traditional, Taiwan) ·
Croatian · Czech · Danish · Dutch · English · Estonian · Finnish · French · German · Greek ·
Hebrew · Hindi · Hungarian · Indonesian · Italian · Japanese · Kannada · Khmer · Korean ·
Lithuanian · Malay · Malayalam · Marathi · Nepali · Nigerian Pidgin · Norwegian · Persian
(Farsi) · Polish · Portuguese (Brazil) · Portuguese (Portugal) · Punjabi (Gurmukhi) ·
Romanian · Russian · Serbian (Cyrillic) · Slovak · Slovenian · Spanish · Swahili · Swedish ·
Tagalog (Filipino) · Tamil · Telugu · Thai · Turkish · Ukrainian · Urdu · Vietnamese

Right-to-left scripts (Arabic, Hebrew, Persian, Urdu) and languages without spaces between
words (Chinese, Japanese, Thai, Khmer, Burmese) included. The `filler` rule understands
English and Persian; `repeated-instructions` and "Example 1:" detection, only English.
**Native speakers: add your language's filler phrases in
[#5](https://github.com/behrouzbk/tokensaver/issues/5).**

## Before / after

`examples/messy_prompt.txt` is a typical customer-support system prompt: polite filler, a
rule written twice, a paragraph pasted twice, and pretty-printed JSON.

![tokensaver on the example prompt: 834 to 665 tokens, 20% fewer input tokens, $422 saved per 1M calls on gpt-4o](https://cdn.jsdelivr.net/gh/behrouzbk/tokensaver@main/assets/tokensaver-og-1200x627.png)

```text
$ tokensaver optimize examples/messy_prompt.txt --apply all

  #  Suggestion                                                    Tokens  $/1k calls  Status
  1  Minify JSON block (140 chars, was 185)  line 13                  -18     $0.0450  applied
  2  Minify JSON block (200 chars, was 392)  line 39                  -43     $0.1075  applied
  3  Duplicate line: “- Never share internal information…”  line 30   -12     $0.0300  applied
  4  Duplicate paragraph: “Please note that you must only…”  line 34  -41     $0.1025  applied
  5  Repeated instruction: “Make sure you keep the answer…”  line 32  -12     $0.0300  applied
  7  Filler: “I would like you to…” (×1)  line 4                      -6     $0.0150  applied
 ...
 15  Long example (~198 tokens)  line 60                             ≤198     $0.4950  flag

╭──────────────────────── Total savings on gpt-4o ─────────────────────────╮
│ Before: 834 tokens                                                       │
│ After:  665 tokens                                                       │
│ Saved:  169 tokens (20.3%) = $0.000423 per call, $0.4225 per 1,000 calls, │
│ $422.50 per 1M calls                                                     │
╰──────────────────────────────────────────────────────────────────────────╯
```

What changed in the prompt:

```diff
-I would like you to please read the customer's message carefully and answer their question.
-As an AI language model, you should always be polite, friendly and professional.
+Read the customer's message carefully and answer their question.
+You should always be polite, friendly and professional.
...
-{
-    "answer": "string",
-    "category": "billing | technical | account | other",
-    ...
-}
+{"answer":"string","category":"billing | technical | account | other","confidence":0.0,...}
...
-- Never share internal information, discount codes or employee names.
-- Make sure you keep the answer under 120 words.
```

With only the default **safe** rules (no wording changes at all), the same prompt drops from
834 to 772 tokens. tokensaver then tells you that the review suggestions would save
107 more, so you decide.

## Install

```bash
pip install prompt-tokensaver
```

The command is `tokensaver`. Requires Python 3.10 or newer. Works on Windows, macOS and
Linux.

## Use with pre-commit

The repo ships a [pre-commit](https://pre-commit.com) hook that scans the `.txt`, `.md` and
`.prompt` files you change and shows their tokens, cost and possible savings. It only reads
files, so it never rewrites a prompt, and it stays offline.

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/behrouzbk/tokensaver
    rev: main  # or a release tag that includes the hook
    hooks:
      - id: tokensaver-scan
        # args: [-m, claude-sonnet-5-5]   # optional, default: gpt-4o
```

Then `pre-commit run --all-files`. The hook only reports; it never edits files and never
blocks a commit because of what it finds.

## Quick start (2 minutes)

```bash
# 1. How many tokens, and what does one call cost?
tokensaver count prompt.txt --model gpt-4o
tokensaver count "Summarize this article in three bullet points."

# 2. Which model is cheapest for this prompt?
tokensaver compare prompt.txt
tokensaver compare prompt.txt --models gpt-4o,claude-sonnet-5-5,gemini-2.5-flash

# 3. What should I change? (safe changes are applied, others are suggested)
tokensaver optimize prompt.txt

# 4. Apply everything you agree with and save a copy (the original is never overwritten)
tokensaver optimize prompt.txt --apply all --output prompt.optimized.txt
tokensaver optimize prompt.txt --apply json,whitespace,filler -o prompt.optimized.txt

# 5. Which prompt files in my project are worth fixing first?
tokensaver scan prompts/

# 6. How much of each request is the system prompt and tools, sent on every call?
tokensaver request --system system.md --tools tools.json --user "Where is my order?"

# 7. Do my requests start with the same bytes, so prompt caching can reuse them?
tokensaver cache-check request1.json request2.json

# 8. Did a prompt change make each successful task cheaper, retries and failures included?
tokensaver task-cost before.jsonl after.jsonl

# Pipe text in with "-", list models and prices
cat prompt.txt | tokensaver count -        # PowerShell: Get-Content prompt.txt | tokensaver count -
tokensaver models
```

Windows paths work as usual: `tokensaver optimize examples\messy_prompt.txt`.

**Want to try it step by step?** [examples/README.md](https://github.com/behrouzbk/tokensaver/blob/main/examples/README.md)
is a ready-made English test: download two sample prompts and a tools file, then measure
the fixed part of a request, optimize a long system prompt (431 → 310 tokens) and measure
again. Every step shows the result you should see.

## Commands and options

Run `tokensaver <command> --help` for the same information in your terminal.

### Input (`count`, `compare`, `optimize`)

`INPUT` can be any of:

| You pass | tokensaver reads |
|---|---|
| `prompt.txt` or `C:\prompts\system.md` | the file (UTF-8; a byte-order mark is ignored) |
| `-` | text piped in on stdin |
| `"Summarize this in 3 bullets."` | the text itself |

A mistyped file name like `promt.txt` is an error, not silently counted as text.

### `tokensaver count INPUT`

Token count and input cost on one model.

| Option | What it does |
|---|---|
| `--model`, `-m` | Model to price against. Default: `gpt-4o`. See `tokensaver models` for all names. |
| `--prices FILE` | Use your own `prices.json` instead of the bundled one. |
| `--json` | Prints JSON instead of tables, for scripts and CI (see [JSON output](#json-output)). |

### `tokensaver compare INPUT`

Tokens and input cost on many models, cheapest first.

| Option | What it does |
|---|---|
| `--models a,b,c` | Only these models (comma-separated). Default: all of them. |
| `--prices FILE` | Use your own `prices.json`. |
| `--json` | Prints JSON instead of tables, for scripts and CI (see [JSON output](#json-output)). |

### `tokensaver optimize INPUT`

Suggestions with the tokens and dollars each one saves, a before/after diff and the
total.

| Option | What it does |
|---|---|
| `--model`, `-m` | Model to measure savings on. Default: `gpt-4o`. |
| `--apply safe` | **Default.** Applies only the safe rules (`json`, `whitespace`). Review rules are listed with their savings but not applied. |
| `--apply all` | Applies every rule. Read the suggestions first. |
| `--apply none` | Applies nothing; just shows the suggestions. |
| `--apply json,duplicates` | Applies only the rules you list. Names: `json`, `whitespace`, `duplicates`, `repeated-instructions`, `filler`, `long-examples`, `long-urls`. |
| `--output FILE`, `-o FILE` | Saves the optimized prompt to `FILE`. Without it, nothing is written. The input file is **never** overwritten. |
| `--force` | Lets `--output` replace a file that already exists. It still refuses to overwrite the input file. |
| `--no-diff` | Hides the before/after diff (it is shown by default). |
| `--cache-hit-rate R` | Also shows what the saving is worth with prompt caching, at a share `R` (0 to 1) of calls that read the prompt from the cache. Off by default. |
| `--tools FILE` | With `--cache-hit-rate`: tool schemas sent with this prompt, so the caching saving covers the whole fixed part. |
| `--prices FILE` | Use your own `prices.json`. |
| `--json` | Prints JSON instead of tables, for scripts and CI (see [JSON output](#json-output)). |

**Savings with prompt caching.** The dollar savings above are at the normal input price.
If this prompt is the cached fixed part of every request, a saved token is worth less on
cached calls: 50% of the input price on `gpt-4o`, 10% on most newer models, 2.5% on Claude
Fable 5.1. `--cache-hit-rate` adds a second summary with the saving per 1,000 calls with
no caching, on the first call (cache write), on a cached call and on average. It warns
when the prompt is too short to be cached at all, and when optimizing would push it
below the minimum, so cached calls would get more expensive.

```bash
tokensaver optimize system.md --apply all --cache-hit-rate 0.9 --tools tools.json
```

Common combinations:

```bash
tokensaver optimize prompt.txt                                   # look first: safe fixes only, nothing saved
tokensaver optimize prompt.txt --apply all -o prompt.min.txt     # apply everything, save a copy
tokensaver optimize prompt.txt --apply json,whitespace,duplicates -o prompt.min.txt
tokensaver optimize prompt.txt -m claude-sonnet-5-5 --no-diff    # savings on Claude, short output
tokensaver optimize prompt.txt --apply all -o prompt.min.txt --force   # re-run and replace the copy
```

### `tokensaver scan FOLDER`

Measures every prompt file in a folder and its subfolders: one row per file with its
tokens, its cost, and what the safe fixes and all fixes would save, biggest saving first,
plus a total. It only reads files; nothing is changed. Run `optimize` on a file to see
its suggestions.

| Option | What it does |
|---|---|
| `--model`, `-m` | Model to measure on. Default: `gpt-4o`. |
| `--glob PATTERN` | File name pattern to include; repeat it for several (`--glob "*.txt" --glob "*.yaml"`). Default: `*.txt *.md *.prompt *.jinja *.jinja2 *.j2`. |
| `--prices FILE` | Use your own `prices.json`. |
| `--json` | Prints JSON instead of tables, for scripts and CI (see [JSON output](#json-output)). |

Hidden folders (such as `.git`), `node_modules`, `__pycache__` and Python virtual
environments are skipped. Files that are not UTF-8 text are listed as skipped.

### `tokensaver request`

Splits a request into its **fixed part**, the system prompt and tool schemas sent with
every call, and the **user message**. The fixed part costs the same whatever the user
types, in any language, so it is often most of the bill and the first thing worth
shrinking.

```bash
tokensaver request --system system.md --tools tools.json --user "Where is my order?"

# The same question in three languages: only the user part changes
tokensaver request --system system.md --tools tools.json \
  --user "Where is my order?" --user "我的订单在哪里？" --user "ਮੇਰਾ ਆਰਡਰ ਕਿੱਥੇ ਹੈ?"
```

You get one table for the fixed part (each part's tokens and cost, and the total) and one
row per user message with the full request size and the fixed part's share of it.

**With prompt caching.** The fixed part comes first in every request and is the same each
time, so providers can cache it. A third table shows what the fixed part costs per call:

- with no caching
- on the first call, which writes it to the cache (1.25× on GPT-6 and Claude, the normal
  price elsewhere)
- on later calls, which read it from the cache (from 2.5% of the input price on Claude
  Fable 5.1 to 50% on `gpt-4o`)
- on average, if you pass `--cache-hit-rate` (for example `0.9` for 9 cached calls in 10)

If the fixed part is shorter than the model's minimum cacheable length, the table is
replaced by a note: that prefix is never cached, so every call pays full price. The
user message is always billed at the normal input price.

```bash
tokensaver request --system system.md --tools tools.json -m claude-sonnet-5-5 --cache-hit-rate 0.9
```

| Option | What it does |
|---|---|
| `--system` | System prompt: a file, `-` for stdin, or the text itself. |
| `--tools` | Tool schemas as JSON: a file or `-`. Accepts a list of tools (OpenAI or Anthropic format), a single tool, or a whole request body with a `tools` key. |
| `--user` | A user message: a file, `-` or the text itself. Repeat it to compare several. Optional. |
| `--cache-hit-rate` | Share of calls that read the fixed part from the prompt cache, from 0 to 1. Adds the average cost per call. Optional. |
| `--model`, `-m` | Model to measure on. Default: `gpt-4o`. |
| `--prices FILE` | Use your own `prices.json`. |
| `--json` | Prints JSON instead of tables, for scripts and CI (see [JSON output](#json-output)). |

At least one of `--system` and `--tools` is required, and only one input can be `-`.
Tool schemas are counted as compact JSON and always shown as estimated (`~`): providers
turn tool definitions into their own hidden format before the model sees them.

Tip: keep the system prompt, tool schemas and format rules in one language (usually
English) and translate only what the user sees. A translated system prompt pays the
language gap on every call, and gives each language its own prompt prefix, so prompt
caching can no longer share it.

### `tokensaver cache-check REQUEST...`

Prompt caching only helps when the start of a request is **byte-identical** to an earlier
one. Providers cache tools first, then the system prompt, then the messages, so one value
that changes on every call (a timestamp, a session ID, the user's tier) near the top of
the system prompt means nothing after it is ever reused, and every call pays full price.

`cache-check` compares two or more requests and shows:

- how many tokens all of them share from the start (the most the cache could reuse)
- where each request leaves that shared prefix: the part (`tools`, `system`,
  `messages[0] (system)`, ...), line and column, and the text there
- whether the difference is in the **fixed part** (tools or system prompt), or only in
  the conversation, which is expected
- what the differing value looks like (date/time, UUID, hex ID, long number), with a tip
  to move it after the static part
- a warning when the shared prefix is below the minimum cacheable length

```bash
# Two real request bodies, as logged by your app
tokensaver cache-check request1.json request2.json

# One system prompt per language, with the same tools in front
tokensaver cache-check system.en.md system.de.md system.it.md --tools tools.json
```

Each input is a file or `-` (stdin, at most once). A JSON object with `tools`, `system`,
`instructions`, `messages` or `input` is read as a request body (OpenAI Chat Completions,
OpenAI Responses or Anthropic Messages). Anything else is read as a plain-text system
prompt. JSON whitespace and indentation don't matter; content and key order do.

| Option | What it does |
|---|---|
| `--tools` | Tool schemas (JSON file or `-`) to put in front of plain-text prompts. Request bodies use their own `tools`. |
| `--min-tokens N` | Warn when the shared prefix is shorter than this. Default: 1,024, OpenAI's minimum for GPT-5.6 and later. Earlier models and other providers differ, so check their docs. `0` turns the warning off. |
| `--model`, `-m` | Model to count tokens with. Default: `gpt-4o`. |
| `--prices FILE` | Use your own `prices.json`. |
| `--json` | Prints JSON instead of tables, for scripts and CI (see [JSON output](#json-output)). |

The shared prefix is an upper bound. Providers cache up to set points (for example the
end of a message), so the part actually cached can be shorter. See your provider's
prompt-caching docs, for example
[OpenAI's](https://developers.openai.com/api/docs/guides/prompt-caching).

### `tokensaver task-cost LOG [LOG]`

Cost per request can drop while cost per task goes up: a shorter prompt that leaves out
an instruction the model needed leads to retries and follow-up turns. `task-cost` reads a
log of **real API calls**, groups them by task and divides all the spend, failures and
retries included, by the number of tasks that passed.

```bash
tokensaver task-cost calls.jsonl                 # one log
tokensaver task-cost before.jsonl after.jsonl    # before and after a prompt change
```

The log is JSON Lines, one call per line:

```text
{"task": "order-123", "type": "refund", "passed": true, "response": {...the raw API response...}}
```

`response` can be a raw Anthropic, OpenAI (Chat Completions or Responses) or Gemini
response; or give `usage` and `model` directly. `passed` can be on any of a task's lines
(the last one wins); tasks without it are shown as unknown and left out of cost per
successful task. `type` is optional and adds a table per task type.

Each call is priced from the usage the provider returned: uncached input, cache reads,
cache writes (including Anthropic's 1-hour writes) and output. So unlike the other
commands, this one sees whether calls actually hit the cache. With two logs you get a
Change column and a line saying whether cost per successful task went up or down,
flagged in red when a change is cheaper per call but more expensive per success. See
[examples/task-cost](https://github.com/behrouzbk/tokensaver/tree/main/examples/task-cost)
for a worked example.

| Option | What it does |
|---|---|
| `--model`, `-m` | Price every call as this model instead of the one named in the log. Dated IDs such as `gpt-4o-2024-08-06` are matched to `gpt-4o` without it. |
| `--prices FILE` | Use your own `prices.json`, for example with your negotiated prices. |
| `--json` | Prints JSON instead of tables. |

### JSON output

`--json` prints one JSON object and nothing else, so you can use tokensaver in scripts
and CI. Non-ASCII text is escaped (`\uXXXX`), so the output is valid on any console.
Dollar amounts are per call, in USD.

```bash
tokensaver optimize prompt.txt --json
```

```json
{
  "source": "prompt.txt",
  "model": "gpt-4o",
  "exact": true,
  "prices_last_updated": "2026-11-07",
  "tokens_before": 834,
  "tokens_after": 772,
  "tokens_saved": 62,
  "percent_saved": 7.43,
  "dollars_saved_per_call": 0.000155,
  "extra_tokens_if_all_applied": 107,
  "tidied": 2,
  "findings": [
    {"rule": "json", "risk": "safe", "title": "Minify JSON block (140 chars, was 185)",
     "line": 13, "see_line": null, "flag_only": false, "tokens": 18,
     "dollars_per_call": 4.5e-05, "applied": true}
  ],
  "saved_to": null
}
```

For example, to fail a CI job when the safe fixes alone would save more than 50 tokens
(this uses [`jq`](https://jqlang.org/)):

```bash
saved=$(tokensaver optimize prompts/system.txt --json | jq .tokens_saved)
[ "$saved" -le 50 ] || { echo "Prompt has $saved tokens of easy savings"; exit 1; }
```

Or to fail when two logged requests no longer share their fixed part:

```bash
tokensaver cache-check req1.json req2.json --json | jq -e '.fixed_part_differs | not'
```

### `tokensaver models` and `tokensaver version`

`models` lists every supported model with its prices and whether counts are exact.
`version` prints the installed version.

## Optimizer rules

Each rule is a small module in [`src/tokensaver/optimizer/`](https://github.com/behrouzbk/tokensaver/tree/main/src/tokensaver/optimizer).
**Safe** rules cannot change meaning and are applied by default. **Review** rules are shown
with their savings and applied only when you ask (`--apply all` or `--apply <rule,...>`).
Code blocks are never changed. Few-shot examples are never reworded.

| Rule | Risk | What it does |
|---|---|---|
| `json` | safe | Minifies pretty-printed JSON. Only whitespace outside strings is removed; the result is re-parsed and compared, so keys, values and number formats stay exactly the same. |
| `whitespace` | safe | Removes trailing spaces, extra blank lines and blank lines at the start and end. Indentation and spaces inside lines are kept. |
| `duplicates` | review | Finds duplicate lines and duplicate or near-duplicate (≥90% similar) paragraphs. |
| `repeated-instructions` | review | Finds the same instruction given twice in different words, such as "Always respond in JSON" and "Remember to always respond in JSON". |
| `filler` | review | Removes polite filler ("I would like you to please…", "As an AI language model…", "Thanks in advance!") and shortens wordy phrases ("in order to" → "to"). |
| `long-examples` | review | Flags few-shot examples over ~150 tokens and prompts with more than 3 examples. Only flags them; it never edits. |
| `long-urls` | review | Strips tracking parameters (utm_*, fbclid, gclid, mc_eid, ref) from URLs over ~80 characters. Other parameters are preserved. |

Every saving is **measured**: tokensaver counts the prompt before and after each change on
the model you chose. Changes that save nothing on that model are not listed. (Safe
whitespace fixes that save 0 tokens are still applied for a tidy file, and reported in one
line.)

## Supported models

Prices are USD per 1M tokens, standard tier, as of **2026-11-07**. They live in
[`src/tokensaver/data/prices.json`](https://github.com/behrouzbk/tokensaver/blob/main/src/tokensaver/data/prices.json) with a source URL for
each model. Edit that file, or pass your own with `--prices my_prices.json`.

**Cached input** is what a token read from the prompt cache costs. **Min. cacheable** is the
shortest prefix the provider caches; `-` means it isn't published (on OpenAI models before
GPT-5.6 it depends on the request settings). Writing to the cache costs 1.25× the input price
on GPT-6 and Claude models (the default, shortest cache) and the normal input price
elsewhere: `cache_write_per_1m` in `prices.json`.

| Model | Provider | Input / 1M | Output / 1M | Cached input / 1M | Min. cacheable | Token count |
|---|---|---:|---:|---:|---:|---|
| gpt-6-astra | OpenAI | $10.00 | $50.00 | $1.00 | 1,024 | estimated |
| gpt-6.1-sol | OpenAI | $2.00 | $10.00 | $0.10 | 1,024 | estimated |
| gpt-6-luna | OpenAI | $0.10 | $0.50 | $0.01 | 1,024 | estimated |
| gpt-5.5 | OpenAI | $5.00 | $30.00 | $0.50 | - | **exact** |
| gpt-5.4-mini | OpenAI | $0.75 | $4.50 | $0.075 | - | **exact** |
| gpt-5-mini | OpenAI | $0.25 | $2.00 | $0.025 | - | **exact** |
| gpt-4.1 | OpenAI | $2.00 | $8.00 | $0.50 | - | **exact** |
| gpt-4.1-mini | OpenAI | $0.40 | $1.60 | $0.10 | - | **exact** |
| gpt-4o | OpenAI | $2.50 | $10.00 | $1.25 | - | **exact** |
| gpt-4o-mini | OpenAI | $0.15 | $0.60 | $0.075 | - | **exact** |
| claude-fable-5-1 | Anthropic | $10.00 | $50.00 | $0.25 | 512 | estimated |
| claude-opus-5-5 | Anthropic | $4.00 | $20.00 | $0.20 | 512 | estimated |
| claude-sonnet-5-5 | Anthropic | $2.00 | $10.00 | $0.10 | 512 | estimated |
| claude-haiku-5-5 | Anthropic | $0.10 | $0.50 | $0.01 | 512 | estimated |
| claude-haiku-4-5 | Anthropic | $1.00 | $5.00 | $0.10 | 4,096 | estimated |
| gemini-4-argon | Google | $2.00 | $10.00 | $0.10 | 4,096 | estimated |
| gemini-3.8-flash | Google | $0.75 | $3.75 | $0.075 | 4,096 | estimated |
| gemini-3.1-pro-preview | Google | $2.00 | $12.00 | $0.20 | 4,096 | estimated |
| gemini-2.5-flash | Google | $0.30 | $2.50 | $0.03 | 2,048 | estimated |
| gemini-2.5-flash-lite | Google | $0.10 | $0.40 | $0.01 | - | estimated |

`gemini-2.5-flash` and `gemini-2.5-flash-lite` are closed to new API users (Google
returns "no longer available to new users"), so they could not be calibrated and use
Gemini 3.8 Flash's factors. They stay in the list for existing users.

Run `tokensaver models` to see the list for your installed version.

## Limitations

Please read this before relying on the numbers.

- **Exact vs estimated.** Counts are exact only for OpenAI models that `tiktoken` maps to a
  tokenizer (shown as "exact"). Claude, Gemini and GPT-6 have no offline tokenizer, so
  tokensaver counts with OpenAI's `o200k_base` and multiplies by a per-model factor from
  `prices.json`. These are always shown with `~` and labelled "estimated". For Claude and
  Gemini the factors are **measured** against the providers' own token counters
  ([calibration](https://github.com/behrouzbk/tokensaver/blob/main/examples/calibration)),
  with separate factors for Arabic, Hebrew, Devanagari, Gurmukhi, Thai, Hangul, Cyrillic,
  Chinese and Japanese text. Claude uses up to 3.9× as many tokens as `o200k` (on
  Punjabi); Gemini stays between 0.7× and 1.25× in every script. English prose is within
  about 5% on both. Code and JSON are about 7–10% low on Gemini, because one factor
  covers all Latin-script text. Other Latin-script languages use the English factor and
  are undercounted on Claude, about 16% for French and 30% for German. GPT-6 factors are
  still a rough guess (there is no counting endpoint to check them). For exact counts,
  use the provider's own token-counting API.
- **Input cost only.** `count`, `compare`, `optimize`, `scan` and `request` price the
  prompt you send. Output tokens, batch discounts and long-context surcharges (for example
  above 200K tokens on Gemini 3.1 Pro or 100K on Claude Haiku 5.5) are not included.
  Prompt-caching prices are used only by `request` and `optimize --cache-hit-rate`,
  and only for the fixed part. `task-cost` is the exception: it prices input, cache and
  output from the usage in your log, at standard-tier prices.
- **Caching estimates are estimates.** They assume the whole fixed part is cached and use
  the default (shortest) cache: 5 minutes on Claude, 30 minutes on GPT-6. Longer caches cost
  more to write, Gemini's explicit caching adds a storage fee, and whether a call actually
  hits the cache depends on traffic, routing and expiry. Use `tokensaver cache-check` to
  make sure the fixed part is identical between calls.
- **Prices go stale.** Check the `last_updated` date in the output. Some listed prices are
  scheduled to change (see the `notes` field in `prices.json`).
- **Languages.** Token counting and the `json`, `whitespace` and `duplicates` rules work
  in every language (tested on 55, see above). The `filler` rule understands English and
  Persian; `repeated-instructions` and "Example 1:" detection, currently English only.
  Claude and Gemini estimates for scripts without a measured factor (for example Bengali,
  Greek, Khmer, Tamil) are less reliable.
- **Message overhead is not counted.** Chat APIs add a few tokens per message for roles
  and formatting. tokensaver counts the text you give it.
- **Rules are heuristics.** Review suggestions can be wrong: a repeated sentence can be
  intentional emphasis, and "duplicate" lines can be real data. That is why they are never
  applied unless you ask.
- **Offline by design.** tokensaver makes no network calls. The tokenizer files ship
  inside the package and are checked against their published SHA-256 hashes.

## Roadmap

- [x] Calibrate the Claude and Gemini estimate factors against official token counters
- [ ] Measured factors for more scripts (Bengali, Greek, Tamil, ...) and for Latin-script
  languages other than English on Claude ([#40](https://github.com/behrouzbk/tokensaver/issues/40))
- [x] `--json` output for CI pipelines and scripts
- [x] Check that requests share a cacheable prefix (`tokensaver cache-check`)
- [x] Prompt-caching cost estimates for the fixed part (`tokensaver request`)
- [ ] Output-token cost estimates ([#38](https://github.com/behrouzbk/tokensaver/issues/38))
- [x] Cost per successful task from logged API usage (`tokensaver task-cost`)
- [x] Directory mode: scan all prompts in a project (`tokensaver scan`)
- [ ] More rules: long URLs ([#35](https://github.com/behrouzbk/tokensaver/issues/35)), unfilled template placeholders
  ([#36](https://github.com/behrouzbk/tokensaver/issues/36)), verbose markdown
- [ ] GitHub Action that comments token savings on pull requests ([#39](https://github.com/behrouzbk/tokensaver/issues/39))
- [x] pre-commit hook ([#37](https://github.com/behrouzbk/tokensaver/issues/37))

Ideas and votes are welcome in the issues.

## How to contribute

⭐ **If tokensaver saved you tokens, a star helps other developers find it.**

Contributions are very welcome: new rules, better heuristics, price updates and bug
reports. Read [CONTRIBUTING.md](https://github.com/behrouzbk/tokensaver/blob/main/CONTRIBUTING.md) for the 5-minute setup. Each rule is one
small file with its own tests, so it is a good first contribution.

**Where to start:**

- 🟢 [Good first issues](https://github.com/behrouzbk/tokensaver/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22):
  small, well-scoped tasks, each one says which files to touch.
- 🌍 **Speak a language other than English?** Add its filler phrases in
  [#5](https://github.com/behrouzbk/tokensaver/issues/5). No coding needed: post the phrases
  and we'll add them. Chinese, Spanish, German, French, Arabic, Hindi and more are open.
- 🙋 [Help wanted](https://github.com/behrouzbk/tokensaver/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22):
  bigger pieces such as the GitHub Action and output-token pricing.
- 💬 Questions or ideas: [Discussions](https://github.com/behrouzbk/tokensaver/discussions).

Comment on an issue to claim it, and you'll get a reply and a review within a few days.

**Contributors:** thank you to everyone who has helped make tokensaver better 🙏

<a href="https://github.com/behrouzbk/tokensaver/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=behrouzbk/tokensaver" alt="tokensaver contributors">
</a>

## Need help cutting your AI costs? Work with me

tokensaver catches the easy wins. If your AI bill is growing and you want a deeper review
of prompts, model choice, caching and architecture, I can help.

👉 **[Get in touch](https://axieo.ca)** or email **info@axieo.ca**

## Support tokensaver

☕ tokensaver is free and MIT licensed. If it saves you money, you can
[buy me a coffee](https://buymeacoffee.com/jiq8aoqxeo).

## License

[MIT](https://github.com/behrouzbk/tokensaver/blob/main/LICENSE)
