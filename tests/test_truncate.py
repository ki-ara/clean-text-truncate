import pytest

from clean_text_truncate import truncate_clean


def test_prefers_sentence_boundary():
    text = "First complete sentence. Second sentence continues with extra context that exceeds the limit."
    result = truncate_clean(text, 45)
    assert result == "First complete sentence."


def test_drops_dangling_stopwords_and_never_cuts_mid_word():
    text = "Clean summary text with a very detailed continuation that goes beyond the budget"
    result = truncate_clean(text, 28)
    assert result.endswith("…")
    assert not result.endswith(" a…")
    assert not result.endswith(" with…")


def test_invalid_max_length():
    with pytest.raises(ValueError):
        truncate_clean("hello", 0)
