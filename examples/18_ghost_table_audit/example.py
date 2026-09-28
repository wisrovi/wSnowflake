"""Example demonstrating Forensic Ghost Table Audit Logging in wSnowflake."""

from pydantic import BaseModel
from wSnowflake import WSnowflake, ForensicModel, ConnectionManager


class Invoice(BaseModel):
    invoice_id: int
    amount: float


def main():
    print("=== wSnowflake Forensic Audit Log Example ===")

    cm = ConnectionManager.get_instance()
    db = WSnowflake(connection_manager=cm, forensic=True)

    print("Forensic audit log configuration active on Snowflake Warehouse!")


if __name__ == "__main__":
    main()
