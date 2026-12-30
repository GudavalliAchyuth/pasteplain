# pasteplain

**Clean text pasted from AI chats, docs and websites before it reaches your code, config or terminal.**

```console
$ pasteplain --report < examples/ai_reply.txt
Sure! Here's a quick fix -- run these commands in your terminal:

    npm install --save-dev eslint...
    echo "done"  # don't forget the "-" flag

Two details: the config uses a non-breaking hyphen and a non-breaking space before kg (10 kg). Also drop the odd zero-width space after this word: invisible.

And remember it is -5 degrees outside.
pasteplain: 15 fixes (quotes 6, dashes 6, spaces 1, invisible 1, ellipsis 1)
```

Chat UIs, docs and rich text editors swap ASCII for typographic lookalikes: `“ ”` instead of `"`, `—` instead of `--`, non-breaking spaces, ellipses, zero-width spaces and bidirectional controls. They look fine in a chat window and break code, shell commands, YAML and JSON the moment you paste them. Some of them, like bidi overrides, can even hide code in plain sight ([Trojan Source](https://trojansource.codes/)).

`pasteplain` turns all of that back into plain ASCII. One command, zero dependencies, Python 3.9 or newer, no network access.

The before file is [examples/ai_reply.txt](examples/ai_reply.txt); the cleaned version is [examples/ai_reply.clean.txt](examples/ai_reply.clean.txt).

## What it fixes

| Kind | Characters | Becomes |
| --- | --- | --- |
| Smart quotes | `‘ ’ ‚ ‛ ′` and `“ ” „ ‟ ″` | `'` and `"` |
| Dashes | `— ―` | `--` (the flag case: `npm install —save-dev` becomes `npm install --save-dev`) |
| Dashes | `– ‒ − ‑ ‐ ⁃` | `-` |
| Unicode spaces | non-breaking, thin, hair, figure, ideographic and 11 more space separators | a normal space |
| Invisible | soft hyphen, zero-width space, word joiner, BOM | removed |
| Joiners | ZWNJ and ZWJ | removed, kept with `--keep-joiners` |
| Bidi and control | directional marks, embeddings, overrides and isolates, C0 controls, DEL | removed, with a warning |
| Ellipsis | `…` | `...` |

Everything not listed above is left untouched: tabs, newlines, CRLF, accented letters, CJK text and plain ASCII punctuation stay as they are.

## Install

```console
pip install git+https://github.com/k8gms4p5gd-gif/pasteplain
```

Or install it in an isolated environment with pipx:

```console
pipx install git+https://github.com/k8gms4p5gd-gif/pasteplain
```

Python 3.9 or newer is the only requirement.

## Use it

As a filter on your clipboard:

```console
# macOS
pbpaste | pasteplain | pbcopy

# Windows PowerShell
Get-Clipboard -Raw | pasteplain | Set-Clipboard

# Linux, Wayland
wl-paste | pasteplain | wl-copy

# Linux, X11
xclip -selection clipboard -o | pasteplain | xclip -selection clipboard
```

On files:

```console
pasteplain reply.txt > clean.txt        # print the cleaned text
pasteplain --report reply.txt           # also print a summary on stderr
pasteplain --check notes.md README.md   # report only; exit 1 if something would change
pasteplain --in-place notes.md          # rewrite files that need it
```

Options:

| Option | What it does |
| --- | --- |
| `--check` | Print one line per input (`clean` or `N fixes (...)`), no cleaned text. Exit 1 if any input would change. |
| `--report` | Print the summary to stderr. |
| `--json` | Print a JSON object instead of text: `changed`, `total`, `counts`, `dangerous`, `text`. With `--check`: `changed` and one entry per file. |
| `-i`, `--in-place` | Rewrite only the files that change. |
| `--keep-joiners` | Keep ZWNJ and ZWJ, which some writing systems and emoji sequences need. |
| `--em-dash single` | Turn em dash and horizontal bar into `-` instead of `--`. |

Exit codes: `0` when the input is clean or was cleaned, `1` when `--check` finds changes, `2` for usage or input errors.

## In pre-commit

```yaml
repos:
  - repo: https://github.com/k8gms4p5gd-gif/pasteplain
    rev: v1.0.0
    hooks:
      - id: pasteplain
```

The hook rewrites the files that need cleaning and fails the run so you can review the diff.

## As a library

```python
from pasteplain import clean_text

result = clean_text("It’s “fine” — ok…")
result.text          # It's "fine" -- ok...
dict(result.counts)  # {'quotes': 3, 'dashes': 1, 'ellipsis': 1}
result.total         # 5
result.dangerous     # False
result.summary()     # '5 fixes (quotes 3, dashes 1, ellipsis 1)'

clean_text("a—b", em_dash="single").text  # 'a-b'
clean_text("a\u200db", keep_joiners=True).changed  # False
```

## Notes and limits

- Text only: input must be UTF-8. Non-UTF-8 input is rejected with exit code 2 instead of being guessed. Stdout is written as raw UTF-8, so CRLF and other bytes are not translated.
- Em dash becomes `--` by default because auto-correct most often produces it from `--`. Use `--em-dash single` if you prefer `-`.
- ZWJ and ZWNJ are removed by default because they break code invisibly. Use `--keep-joiners` for emoji and languages that need them.
- Cleaning is idempotent: run it twice and nothing changes.
- It is not a prose editor. It does not touch ASCII punctuation, spelling or Markdown formatting.
- `--in-place` keeps the file mode and only writes files whose text actually changed. A UTF-8 BOM at the start of a file is removed, because it is one of the invisible characters.

## Development

```console
python -m unittest discover -s tests -v
```

Issues and pull requests are welcome. Licensed under the [MIT License](LICENSE).
