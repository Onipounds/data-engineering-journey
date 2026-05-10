"""
Generate a realistic cyberphysical-asset SQLite database for SQL practice.

Three tables simulate an industrial monitoring system:
- assets: BMS modules, motor controllers, PLCs across UK plants
- sensor_readings: voltage / temperature / current readings over a week
- maintenance_events: inspections, repairs, replacements with cost data

Run:    uv run generate_db.py
Output: cyberphysical_assets.db

The data is deliberately small (a few hundred rows) so queries return fast
and you can spot patterns visually. Reproducible via random.seed(42).
"""

import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).parent / "cyberphysical_assets.db"


def main() -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE assets (
            asset_id INTEGER PRIMARY KEY,
            asset_name TEXT NOT NULL,
            asset_type TEXT NOT NULL,
            location TEXT NOT NULL,
            installed_date DATE NOT NULL,
            operational_status TEXT NOT NULL DEFAULT 'active'
        );

        CREATE TABLE sensor_readings (
            reading_id INTEGER PRIMARY KEY,
            asset_id INTEGER NOT NULL,
            reading_timestamp DATETIME NOT NULL,
            sensor_type TEXT NOT NULL,
            value REAL NOT NULL,
            unit TEXT NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (asset_id) REFERENCES assets(asset_id)
        );

        CREATE TABLE maintenance_events (
            event_id INTEGER PRIMARY KEY,
            asset_id INTEGER NOT NULL,
            event_date DATE NOT NULL,
            event_type TEXT NOT NULL,
            technician_name TEXT NOT NULL,
            cost_gbp REAL,
            notes TEXT,
            FOREIGN KEY (asset_id) REFERENCES assets(asset_id)
        );
        """
    )

    assets = [
        (1, "BMS-Pack-A1", "BMS", "Coventry-Plant-1", "2024-03-15", "active"),
        (2, "BMS-Pack-A2", "BMS", "Coventry-Plant-1", "2024-03-15", "active"),
        (3, "BMS-Pack-B1", "BMS", "Solihull-Plant-2", "2023-11-01", "active"),
        (4, "Motor-Ctrl-X1", "Motor Controller", "Coventry-Plant-1", "2024-01-20", "active"),
        (5, "Motor-Ctrl-X2", "Motor Controller", "Solihull-Plant-2", "2024-06-10", "active"),
        (6, "PLC-Line-3", "PLC", "Coventry-Plant-1", "2022-09-05", "maintenance"),
        (7, "PLC-Line-4", "PLC", "Solihull-Plant-2", "2023-02-12", "active"),
        (8, "BMS-Pack-C1", "BMS", "Cambridge-Lab", "2025-01-30", "active"),
        (9, "Motor-Ctrl-Y1", "Motor Controller", "Cambridge-Lab", "2025-03-22", "active"),
        (10, "PLC-Line-5", "PLC", "Cambridge-Lab", "2024-08-14", "decommissioned"),
    ]
    cur.executemany("INSERT INTO assets VALUES (?,?,?,?,?,?)", assets)

    random.seed(42)
    base_time = datetime(2026, 5, 1, 0, 0, 0)
    readings: list[tuple] = []
    rid = 1

    for day in range(7):
        for hour in range(0, 24, 2):
            for asset_id, _, asset_type, _, _, status in assets:
                if status == "decommissioned":
                    continue
                ts = (base_time + timedelta(days=day, hours=hour)).isoformat()

                if asset_type == "BMS":
                    v = round(random.uniform(3.6, 4.1) + random.gauss(0, 0.05), 3)
                    vs = "normal" if 3.7 <= v <= 4.05 else ("warning" if v < 3.7 else "critical")
                    readings.append((rid, asset_id, ts, "voltage", v, "V", vs))
                    rid += 1

                    t = round(random.uniform(20, 35) + random.gauss(0, 2), 2)
                    ts_status = "normal" if t <= 40 else ("warning" if t <= 50 else "critical")
                    readings.append((rid, asset_id, ts, "temperature", t, "C", ts_status))
                    rid += 1

                elif asset_type == "Motor Controller":
                    c = round(random.uniform(5, 25), 2)
                    cs = "normal" if c <= 20 else "warning"
                    readings.append((rid, asset_id, ts, "current", c, "A", cs))
                    rid += 1

                    t = round(random.uniform(40, 70) + random.gauss(0, 3), 2)
                    ts_status = "normal" if t <= 65 else ("warning" if t <= 80 else "critical")
                    readings.append((rid, asset_id, ts, "temperature", t, "C", ts_status))
                    rid += 1

                elif asset_type == "PLC":
                    cycles = random.randint(50, 200)
                    readings.append((rid, asset_id, ts, "cycle_count", cycles, "cycles", "normal"))
                    rid += 1

    cur.executemany("INSERT INTO sensor_readings VALUES (?,?,?,?,?,?,?)", readings)

    events = [
        (1, 6, "2026-04-28", "repair", "Sarah Chen", 1250.00, "Replaced faulty I/O module"),
        (2, 1, "2026-04-15", "inspection", "James Patel", 150.00, "Quarterly inspection - all OK"),
        (3, 4, "2026-03-22", "replacement", "Sarah Chen", 3400.50, "Motor controller replacement after thermal event"),
        (4, 10, "2026-02-10", "decommission", "Emma Williams", 800.00, "End of life decommissioning"),
        (5, 2, "2026-04-15", "inspection", "James Patel", 150.00, "Quarterly inspection - cell drift detected"),
        (6, 7, "2026-01-05", "repair", "David Okafor", 950.00, "Software update and recalibration"),
        (7, 3, "2026-05-02", "inspection", "Sarah Chen", 175.00, "Routine inspection"),
        (8, 5, "2026-04-30", "repair", "David Okafor", 600.00, "Replaced damaged cabling"),
        (9, 8, "2026-04-12", "inspection", "James Patel", 150.00, "Initial inspection - new install"),
        (10, 9, "2026-04-20", "inspection", "Emma Williams", 175.00, "Calibration check"),
        (11, 1, "2026-01-22", "repair", "Sarah Chen", 425.00, "BMS firmware update"),
        (12, 6, "2026-02-15", "inspection", "David Okafor", 150.00, "Inspection - flagged for repair"),
        (13, 4, "2025-12-10", "inspection", "James Patel", 150.00, "Inspection - no issues"),
        (14, 7, "2025-11-28", "repair", "Emma Williams", 1100.00, "Sensor module replacement"),
        (15, 2, "2025-10-15", "inspection", "Sarah Chen", 150.00, "Inspection - all good"),
    ]
    cur.executemany("INSERT INTO maintenance_events VALUES (?,?,?,?,?,?,?)", events)

    conn.commit()
    conn.close()

    print(f"✓ Database created at {DB_PATH}")
    print(f"  - {len(assets)} assets")
    print(f"  - {len(readings)} sensor readings")
    print(f"  - {len(events)} maintenance events")


if __name__ == "__main__":
    main()
