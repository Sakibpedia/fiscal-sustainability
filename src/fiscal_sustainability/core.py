"""Analytics engine for Fiscal Sustainability.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    debt = float(data["debt_gdp"])
    deficit = float(data["primary_deficit_gdp"])
    growth = float(data["growth"])
    interest = float(data["interest_rate"])
    snowball = (interest - growth) / (1 + growth) * debt
    change = deficit + snowball
    required_primary = -snowball
    return {"debt_gdp": debt, "annual_change_gdp": round(change, 4),
            "snowball_effect": round(snowball, 4),
            "required_primary_balance_gdp": round(required_primary, 4),
            "sustainable": change <= 0}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    state = "sustainable" if result["sustainable"] else "unsustainable"
    return (f"AI analyst: debt dynamics are {state}; the primary balance needed to stabilise "
            f"debt is {result['required_primary_balance_gdp']}% of GDP.")
