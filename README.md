# clean-text-truncate

Sentence- and word-boundary-safe text truncation in pure Python — avoids mid-word cuts and dangling articles or pronouns (English & German).

## Usage

```python
from clean_text_truncate import truncate_clean

truncate_clean(
    "A clear first sentence ends here. The second sentence adds much more detail.",
    50,
)
# 'A clear first sentence ends here.'
```

## Run tests

```bash
pytest -q
```

MIT License · Copyright (c) 2026 Jurassic Science Ltd
