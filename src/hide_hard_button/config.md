# Hide Hard Button — Configuration

## `key_2_behavior`

Controls what happens when you press the `2` key during review on cards where **Hard** is hidden (3- and 4-button cards):

- `"disable"` *(default)* — Pressing `2` does nothing.
- `"remap_to_good"` — Pressing `2` grades the card as **Good** (ease `3`).
- `"allow"` — Pressing `2` still grades the card as **Hard** (ease `2`), even though the button is hidden.

Changes take effect immediately on the next card review without restarting Anki. Any unrecognized value falls back to `"disable"`.

*(Note: On 2-button cards where ease `2` is **Good**, this add-on leaves both the button and the `2` key untouched.)*
