from db.database import SessionLocal
from db.models import PerformanceMetrics

def seed_performance_metrics():
    db = SessionLocal()
    try:
        # Check if we already have data for this year
        year_str = "2025-2026"
        existing = db.query(PerformanceMetrics).filter(PerformanceMetrics.year == year_str).first()
        if existing:
            print(f"Performance metrics for year {year_str} already exists. Updating...")
            metric = existing
        else:
            print(f"Seeding performance metrics for year {year_str}...")
            metric = PerformanceMetrics(year=year_str)

        # Wind Metrics
        metric.generation_turbine_level = 60405546
        metric.plf_wind_percent = 36.48
        metric.realised_kwh_cap_consumption_wind = 45554574
        metric.sale_of_energy = 1270582
        metric.over_injection = 4388554
        
        # Solar Metrics
        metric.solar_generation = 13088326
        metric.plf_solar_percent = 16.98
        metric.realised_kwh_cap_consumption_solar = 11288891
        
        # Consumption Metrics
        metric.total_plant_consumption = 76726520.9
        metric.total_re_consumption_capex = 56843465
        metric.re_percent_capex = 74.09
        metric.total_re_consumption_tpa = 1458780
        metric.re_percent_tpa = 1.90
        
        # Overall RE
        metric.total_re_percent = 75.99
        
        # Loss Metrics – Actual
        metric.actual_losses_sale_of_energy = 13580390
        metric.actual_losses_realised_kwh_cap_consumption_wind = 22.48
        metric.actual_losses_solar_generation = 1799435
        metric.actual_losses_realised_kwh_cap_consumption_solar = 13.75
        
        # Loss Metrics – Without Over Injection
        metric.losses_without_over_injection_realised_kwh_cap_consumption = 9191836
        metric.losses_without_over_injection_percent = 15.00
        
        # Banking Loss
        metric.banking_loss_percent_wind = 4.44
        metric.banking_loss_percent_solar = 2.97

        if not existing:
            db.add(metric)
            
        db.commit()
        print("Successfully seeded performance metrics.")
    except Exception as e:
        print(f"Error seeding performance metrics: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_performance_metrics()
