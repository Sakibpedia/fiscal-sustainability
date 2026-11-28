"""Tests for Fiscal Sustainability.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from fiscal_sustainability.core import ai_insight, analyze

SAMPLE = {'debt_gdp': 90, 'primary_deficit_gdp': 2, 'growth': 2, 'interest_rate': 4}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
