# richMessageLib

A lightweight library for working with Telegram **Rich Messages** in **aiogram**.

## Requirements

- Python >= 3.10
- `aiogram>=3.34.0`

## Installation

```bash
pip install git+https://github.com/gardenyab/richMessageLib.git
```

## Quick Start

Call `init()` once when starting your bot:

```python
import richMessageLib

richMessageLib.init()
```

After that:
- `Bot.send_message(...)`, `Message.edit_text(...)` and `Message.reply(...)` automatically detect Rich Message HTML tags and send it.
- `Message.html_text` returns HTML generated from `message.rich_message` if available; otherwise it falls back to standard `aiogram` behavior.

## Example

```python
await message.reply(
    "<h2>Heading</h2>"
    "<p>Plain text, <mark>highlighted</mark>, and math: <tg-math>sin^2\\alpha+\\cos^2\\alpha=1</tg-math></p>"
    "<figure>"
    "<img src='tg://photo?id=FILE_ID'>"
    "<figcaption>Photo caption</figcaption>"
    "</figure>"
)
```

## License

GNU Affero General Public License v3.0 ([LICENSE](LICENSE)).
