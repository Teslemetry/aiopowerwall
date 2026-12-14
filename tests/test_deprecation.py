"""aiopowerwall warns on import that it is deprecated."""

from __future__ import annotations

import importlib

import pytest

import aiopowerwall


def test_import_warns_deprecated() -> None:
    with pytest.warns(DeprecationWarning, match=r"tesla_fleet_api\.tesla\.powerwall"):
        importlib.reload(aiopowerwall)
