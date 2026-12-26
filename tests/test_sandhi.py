#!/usr/bin/env python

"""Tests for `sandhi` package."""


import pytest

from sandhi import sandhi
from indic_transliteration.sanscript import DEVANAGARI

S = sandhi.Sandhi()


# Small test to check for proper handling of avagraha
def test_avagraha():
    """Sample pytest test function with the pytest fixture as an argument."""
    results = S.sandhi("ते", "अपि", DEVANAGARI)
    assert results[0][0] == "तेऽपि"


@pytest.mark.parametrize(
    ("second", "prakriti_bhava", "avan_adesha"),
    [
        ("अश्व", "गो अश्व", "गवाश्व"),
        ("अग्नि", "गो अग्नि", "गवाग्नि"),
        ("अत्र", "गो अत्र", "गवात्र"),
    ],
)
def test_go_before_a_vowel_retains_both_optional_forms(
    second, prakriti_bhava, avan_adesha
):
    """6.1.122–123: गो before अ should retain प्रकृतिभाव and अवङादेश."""
    results = S.sandhi("गो", second, DEVANAGARI)
    forms = {result[0] for result in results}

    assert prakriti_bhava in forms
    assert avan_adesha in forms



def test_visarga_before_p_uses_upadhmaniya_without_spurious_vowel():
    """Before प/फ, 8.3.37 gives उपध्मानीय; do not infer सामर्थ्य."""
    results = S.sandhi("अग्निः", "पूर्वेभिः", DEVANAGARI)
    forms = [row[0] for row in results]

    assert "अग्नि><पूर्वेभिः" in forms
    assert any(
        row[0] == "अग्नि><पूर्वेभिः" and "उपध्मानीय" in row[2]
        for row in results
    )
    assert "अग्निः पूर्वेभिः" in forms
    assert all("अग्निइ" not in form for form in forms)
    assert not any("अग्निष्पूर्वेभिः" == form for form in forms)


def test_visarga_before_k_uses_jihvamuliya():
    """Before क/ख, 8.3.37 gives जिह्वामूलीय, not उपध्मानीय."""
    results = S.sandhi("अग्निः", "कर्म", DEVANAGARI)
    assert any(row[0] == "अग्नि><कर्म" and "जिह्वामूलीय" in row[2] for row in results)


def test_samarthya_svara_rule_is_explicit_opt_in():
    """8.3.44 is emitted only when the caller establishes सामर्थ्य."""
    default_results = S.sandhi("अग्निः", "पूर्वेभिः", DEVANAGARI)
    samarthya_results = S.sandhi(
        "अग्निः", "पूर्वेभिः", DEVANAGARI, samarthya=True
    )

    assert not any(row[0] == "अग्निष्पूर्वेभिः" for row in default_results)
    assert any(row[0] == "अग्निष्पूर्वेभिः" for row in samarthya_results)
