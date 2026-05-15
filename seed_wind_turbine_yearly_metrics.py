from db.database import SessionLocal
from db.models import WindTurbineYearlyMetrics

def seed_wind_turbine_yearly_metrics():
    db = SessionLocal()
    try:
        year_str = "2025-2026"

        # Input data
        data = [
            ("GIL001", 6350974),
            ("GIL002", 6257418),
            ("GIL003", 7133907),
            ("GIL004", 6357564),
            ("GIL005", 6224786),
            ("GIL006", 6293358),
            ("GIL007", 7403476),
            ("GIL008", 7444507),
            ("GIL009", 6939556),
        ]

        print(f"Seeding WTG yearly metrics for {year_str}...")

        for wtg, generation_value in data:
            existing = db.query(WindTurbineYearlyMetrics).filter(
                WindTurbineYearlyMetrics.year == year_str,
                WindTurbineYearlyMetrics.wtg == wtg
            ).first()

            if existing:
                # Update existing record
                existing.generation_turbine_level = generation_value
                print(f"Updated {wtg}")
            else:
                # Insert new record
                record = WindTurbineYearlyMetrics(
                    year=year_str,
                    wtg=wtg,
                    generation_turbine_level=generation_value
                )
                db.add(record)
                print(f"Inserted {wtg}")

        db.commit()
        print("Successfully seeded wind turbine yearly metrics.")

    except Exception as e:
        print(f"Error seeding wind turbine yearly metrics: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_wind_turbine_yearly_metrics()