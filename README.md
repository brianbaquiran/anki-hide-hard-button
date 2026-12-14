# Hide Hard Button (Anki Add-on)

[![CI](https://github.com/brianbaquiran/anki-hide-hard-button/actions/workflows/ci.yml/badge.svg)](https://github.com/brianbaquiran/anki-hide-hard-button/actions/workflows/ci.yml)
[![Coverage](https://raw.githubusercontent.com/brianbaquiran/anki-hide-hard-button/badges/coverage.svg)](https://github.com/brianbaquiran/anki-hide-hard-button/actions/workflows/ci.yml)

Removes **only** the **Hard** answer button from Anki Desktop while keeping **Again**, **Good**, and **Easy**.

## Features

- Hides the **Hard** button (`ease = 2`) on 3- and 4-button cards.
- Preserves **Good** on 2-button cards.
- Configurable `2` key behavior via **Tools -> Add-ons -> Hide Hard Button -> Config**:
  - `"disable"` *(default)*: Pressing `2` does nothing.
  - `"remap_to_good"`: Pressing `2` grades as **Good**.
  - `"allow"`: Pressing `2` still grades as **Hard**.

## Build & Local Install

```powershell
python build.py
```

This creates `dist/hide_hard_button.ankiaddon`, which can be:
- Installed locally via **Tools -> Add-ons -> Install from file...** (or `python build.py --install-local` to copy directly into `%APPDATA%\Anki2\addons21\hide_hard_button`).
- Uploaded directly to AnkiWeb.

## Tests

```powershell
python -m unittest discover -s tests -v
```

## License

Copyright (c) 2026 Brian Baquiran. All rights reserved.
