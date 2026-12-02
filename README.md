# return-window

Shops answering can I still return this.

If today is after the window, the reply says closed and does not say refund. If it is inside the window, the reply says open and includes the end date.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/return-window
```

Manual:

```bash
cp -r skills/return-window ~/.claude/skills/return-window
```

## Command

```bash
python skills/return-window/scripts/check.py check skills/return-window/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
