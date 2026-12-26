#!/usr/bin/env python

"""Tests for `sandhi` package."""


from sandhi import sandhi
from indic_transliteration.sanscript import DEVANAGARI

S = sandhi.Sandhi()


# Small test to check for proper handling of avagraha
def test_avagraha():
    """Sample pytest test function with the pytest fixture as an argument."""
    results = S.sandhi("ते", "अपि", DEVANAGARI)
    assert results[0][0] == "तेऽपि"


def test_go_ashva_optional_sandhi():
    """गो + अश्व should retain both forms permitted by the goḥ rules."""
    results = S.sandhi("गो", "अश्व", DEVANAGARI)
    forms = {result[0] for result in results}

    assert "गो अश्व" in forms
    assert "गवाश्व" in forms
