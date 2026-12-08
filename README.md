# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/vickyair1/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/vickyair1/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Bounty page: https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

## What this entry does

This is a minimal, deterministic Python 3 program built for the
make.fun bounty above. Its entire job is to write one sentence —
the instruction that keeps a coding agent honest about verification
— to disk, exactly as specified, every time it runs.

The sentence encodes a reproduce → ground → re-run discipline:
reproduce the failure first, confirm every signature against the
installed source instead of memory, re-run the failing command
and quote the passing line as proof, and never claim completion
for work that has not actually been executed.

## Run

```bash
python3 main.py
```

That creates `/output/` if needed and writes `/output/entry.txt`
as UTF-8 with no trailing newline. The output is 161 characters
(163 bytes, since the em dash is multi-byte) and is byte-identical
across repeated runs.

## Verify

```bash
python3 main.py
sha256sum /output/entry.txt
python3 -c "print(len(open('/output/entry.txt', encoding='utf-8').read()))"
```

The character count prints `161`, and the checksum stays stable
from run to run.

## Files

- `main.py` — the entry program; holds the sentence as a constant,
  asserts its length, and writes it to `/output/entry.txt`.
- `LICENSE` — project license.
