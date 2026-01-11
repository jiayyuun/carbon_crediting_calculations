class BaselineAuditor:
    """
    Phase 4: Comparing the Historical Reality to the AI-Predicted Saved State.
    """
    def __init__(self, area_ha=100):
        self.area_ha = area_ha
        # IPCC Standard: ~0.91 tCO2/ha/yr for every 1cm of Water Table Depth (WTD) #this part need to check
        self.oxidation_constant = 0.91 

    def calculate_actual_historical_loss(self, observed_wtd_daily):
        """
        Calculates the carbon lost based on the 2014-2015 reality.
        observed_wtd_daily: The average WTD from your PeatGuard-v2/Sensor correlation.
        """
        # Annual Loss = WTD * Constant * Area
        annual_loss = abs(observed_wtd_daily) * self.oxidation_constant * self.area_ha
        return annual_loss

    def calculate_gross_carbon_saved(self, actual_loss, predicted_rewetted_loss):
        """
        The 'Gross Carbon Saved' is the difference between:
        1. Actual Historical Loss (Reality)
        2. Predicted Rewetted Loss (AI Model Output)
        """
        gross_saved = actual_loss - predicted_rewetted_loss
        
        # Ensure we don't return negative savings
        return max(0, gross_saved)