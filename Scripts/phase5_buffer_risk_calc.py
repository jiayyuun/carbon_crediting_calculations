class FinanceLogic:
    def __init__(self, buffer_rate=0.20):
        # Standard buffer is 20%, but can be adjusted based on project risk
        self.buffer_rate = buffer_rate

    def calculate_net_credits(self, actual_emissions, predicted_saved_emissions):
        """
        Final step in the pipeline:
        1. Calculates Gross Saved (Actual - Predicted)
        2. Applies the Risk Buffer 'haircut'
        """
        # Gross avoided emissions (The 'Carbon Saved')
        gross_saved = max(0, actual_emissions - predicted_saved_emissions)
        
        # The Buffer: Credits held back in case of future fires or leaks
        buffer_amount = gross_saved * self.buffer_rate
        
        # Final tradable assets
        net_tradable = gross_saved - buffer_amount
        
        return {
            "gross_avoided_tco2e": round(gross_saved, 2),
            "buffer_withheld_tco2e": round(buffer_amount, 2),
            "net_tradable_credits": round(net_tradable, 2),
            "buffer_percentage": f"{self.buffer_rate * 100}%"
        }