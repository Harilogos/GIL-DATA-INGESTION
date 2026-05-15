import pandas as pd
from db.database import SessionLocal
from db.models import GridCostComponent, WindSolarCostComponent, TodTariff

def parse_val(val):
    if pd.isna(val) or val == '' or str(val).strip() == '-' or str(val).lower() == 'nan':
        return 0.0
    try:
        return float(str(val).replace(',', '').strip())
    except:
        return 0.0

def seed_cost_components():
    db = SessionLocal()
    try:
        print("Reading cost component data from Excel...")
        grid_file = 'DATA/grid_cost_component.xlsx'
        wind_solar_file = 'DATA/wind_solar_cost_component.xlsx'

        # Seed Grid Cost Component
        try:
            print("Processing Grid Cost Components...")
            grid_df = pd.read_excel(grid_file, sheet_name=0) # Read first sheet
            for index, row in grid_df.iterrows():
                if pd.isna(row['month']):
                    continue
                month_val = str(row['month']).strip()
                existing = db.query(GridCostComponent).filter_by(month=month_val).first()
                if not existing:
                    new_record = GridCostComponent(
                        month=month_val,
                        demand_in_kva=parse_val(row.get('Demand in KVA', 0)),
                        energy_in_kvah=parse_val(row.get('Energy in KVAh', 0)),
                        bulk_discount=parse_val(row.get('Bulk Discount', 0)),
                        wheeling_charges=parse_val(row.get('Wheeling Charges', 0)),
                        tod_tariff=parse_val(row.get('ToD Tariff', 0)),
                        fca=parse_val(row.get('FCA', 0)),
                        ed=parse_val(row.get('ED', 0)),
                        tax_on_sale=parse_val(row.get('Tax on sale', 0)),
                        incremental_rebate=parse_val(row.get('Incremental rebate', 0)),
                        debit_bill_adj=parse_val(row.get('Debit Bill Adj (previous Incremental rebate)', 0)),
                        gom_merc_subsidy=parse_val(row.get('GoM/MERC Subsidy', 0)),
                        principle_arrears=parse_val(row.get('Principle arrears', 0)),
                        prompt_payment_discount=parse_val(row.get('Prompt payment Discount', 0))
                    )
                    db.add(new_record)
        except Exception as e:
            print(f"Error processing Grid Cost Component: {e}")

        # Seed ToD Tariff
        try:
            print("Processing ToD Tariff from Grid file...")
            tod_df = pd.read_excel(grid_file, sheet_name='tod_tariff')
            for index, row in tod_df.iterrows():
                if pd.isna(row['month']):
                    continue
                month_val = str(row['month']).strip()
                existing = db.query(TodTariff).filter_by(month=month_val).first()
                if not existing:
                    new_record = TodTariff(
                        month=month_val,
                        a=parse_val(row.get('A', 0)),
                        b=parse_val(row.get('B', 0)),
                        c=parse_val(row.get('C', 0)),
                        d=parse_val(row.get('D', 0))
                    )
                    db.add(new_record)
        except Exception as e:
            print(f"Error processing ToD Tariff: {e}")

        # Seed Wind Solar Cost Component
        try:
            print("Processing Wind Solar Cost Components...")
            ws_df = pd.read_excel(wind_solar_file, sheet_name=0) # Read first sheet
            for index, row in ws_df.iterrows():
                if pd.isna(row['month']):
                    continue
                month_val = str(row['month']).strip()
                existing = db.query(WindSolarCostComponent).filter_by(month=month_val).first()
                if not existing:
                    new_record = WindSolarCostComponent(
                        month=month_val,
                        om_charges=parse_val(row.get('O&M Charges', 0)),
                        transmission_charges=parse_val(row.get('Transmission Charges', 0)),
                        wheeling_charges=parse_val(row.get('Wheeling Charges', 0)),
                        scheduling_charges=parse_val(row.get('Scheduling Charges', 0)),
                        deviation_charges=parse_val(row.get('Deviation Charges', 0)),
                        asset_mc=parse_val(row.get('Asset MC', 0)),
                        operating_charges_msedcl=parse_val(row.get('Operating charges to MSEDCL', 0)),
                        oa_application_charges=parse_val(row.get('OA Application Charges', 0)),
                        startup_power_bill=parse_val(row.get('Startup Power Bill', 0)),
                        gst_reversal=parse_val(row.get('GST Reversal', 0)),
                        depreciation=parse_val(row.get('Depreciation', 0)),
                        tos=parse_val(row.get('ToS', 0)),
                        overheads=parse_val(row.get('Overheads', 0))
                    )
                    db.add(new_record)
        except Exception as e:
            print(f"Error processing Wind Solar Cost Component: {e}")

        db.commit()
        print("Cost component data seeded successfully.")
    except Exception as e:
        print(f"Error overall seeding: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_cost_components()
