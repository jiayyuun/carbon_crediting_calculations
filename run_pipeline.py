# Updated imports to match your 'Phase' file naming convention
from Scripts.phase1a_sensor_data_ingestion import HistoricalSensorIngestion
from Scripts.phase1b_satelllite_data_retrieval import HistoricalSatelliteRetrieval
from Scripts.phase2_tft_logic import PeatAIModel
from Scripts.phase3_equations import PeatScienceLogic
from Scripts.phase4_compare_baseline import BaselineAuditor
from Scripts.phase5_buffer_risk import FinanceLogic
def run_2014_2015_retrospective_audit():
    print("--- Initializing 2014-2015 Carbon Credit Audit ---")
    
    # 1. SETUP: 1km x 1km Area at target coordinates
    X_COORD, Y_COORD = 873067, -283558
    AREA_HA = 100
    HEATMAP_SUBSIDENCE = 5.2 # From your PeatGuard-v2 data (cm/year)

    # 2. INGESTION (Phase 1)
    sat_retriever = HistoricalSatelliteRetrieval(X_COORD, Y_COORD)
    sat_data = sat_retriever.pull_all_historical_layers()
    
    sensor_tool = HistoricalSensorIngestion()
    obs_wtd_df = sensor_tool.get_wtd_series(scenario="observed")
    rewet_wtd_df = sensor_tool.get_wtd_series(scenario="rewetted")

    # 3. AI CORRELATION (Phase 2)
    ai_engine = PeatAIModel()
    ai_engine.correlate_heatmap_to_wtd([HEATMAP_SUBSIDENCE], [obs_wtd_df['wtd_cm'].mean()])
    
    # 4. QUANTIFICATION (Phase 3)
    science = PeatScienceLogic(area_ha=AREA_HA)
    
    # Actual Emissions (Observed)
    actual_soil_loss = sum([science.calculate_soil_emissions(w) for w in obs_wtd_df['wtd_cm']])
    # Add fire loss (Example: 15ha burn scar detected in 2015)
    fire_loss = science.calculate_fire_emissions(burn_area_ha=15, stratum_type="High Forest")
    total_actual = actual_soil_loss + fire_loss
    
    # Predicted Emissions (Rewetted)
    predicted_loss = sum([science.calculate_soil_emissions(w) for w in rewet_wtd_df['wtd_cm']])

    # 5. BASELINE COMPARISON & FINANCE (Phases 4 & 5)
    auditor = BaselineAuditor(area_ha=AREA_HA)
    gross_saved = auditor.calculate_gross_carbon_saved(total_actual, predicted_loss)
    
    finance = FinanceLogic(buffer_rate=0.20)
    final_report = finance.calculate_net_credits(total_actual, predicted_loss)

    print(f"\nAUDIT COMPLETE")
    print(f"Gross Avoided Emissions: {final_report['gross_avoided_tco2e']} tCO2e")
    print(f"Net Tradable Credits: {final_report['net_tradable_credits']} tCO2e")

if __name__ == "__main__":
    run_2014_2015_retrospective_audit()