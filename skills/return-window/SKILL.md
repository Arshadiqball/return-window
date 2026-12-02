---
name: return-window
description: "The reply must say open or closed based on the order date plus the window, and a closed window cannot offer a refund. Use when answering a return question."
license: MIT
---

# Return window

If today is after the window, the reply says closed and does not say refund. If it is inside the window, the reply says open and includes the end date.

This is for Shops answering can I still return this. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Give the order date, the window in days, and today's date.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "ordered": "2026-11-01",
  "days": 30,
  "today": "2026-12-02",
  "reply": "This return is closed."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the reply. Do not invent a longer window.

Ask: Ship it, or change it?
