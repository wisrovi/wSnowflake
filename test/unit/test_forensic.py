"""Unit tests for forensic audit log model and options in wSnowflake."""

import pytest
from unittest.mock import MagicMock
from wSnowflake import WSnowflake, ForensicModel


def test_forensic_model_fields():
    fm = ForensicModel(
        table_name="sales",
        action="INSERT",
        before=None,
        after='{"id": 100, "amount": 250.5}',
        created_at="2026-09-28T08:00:00Z",
    )
    assert fm.__tablename__ == "_forensic_audit_log"
    assert fm.table_name == "sales"
    assert fm.action == "INSERT"


def test_wsnowflake_forensic_mode():
    cm = MagicMock()
    db = WSnowflake(connection_manager=cm, forensic=True)
    assert db.forensic is True

    db_disabled = WSnowflake(connection_manager=cm, forensic=False)
    assert db_disabled.forensic is False
