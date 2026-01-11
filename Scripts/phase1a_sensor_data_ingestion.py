import pandas as pd
import numpy as np

class HistoricalSensorIngestion:
    """
    Phase 1a: Providing daily Water Table Depth (WTD) for the 2014-2015 window.
    """
    def __init__(self, start_date='2014-01-01', end_date='2015-12-31'):
        self.dates = pd.date_range(start=start_date, end=end_date)
        
    def get_wtd_series(self, scenario="observed"):
        """
        'observed' = Drained reality (high emissions).
        'rewetted' = AI-predicted saved state (low emissions).
        """
        np.random.seed(42)
        
        if scenario == "observed":
            # Drained base at -60cm.
            # 2015 El Niño drop: adds an extra -30cm drainage during that year.
            base_wtd = -60
            drought_effect = np.array([0 if d.year == 2014 else -30 for d in self.dates])
            noise = np.random.normal(0, 5, len(self.dates))
            wtd_values = base_wtd + drought_effect + noise
            
        else:
            # Rewetted state: Target depth between -5 and -10cm.
            wtd_values = np.random.normal(-7, 2, len(self.dates))
            
        return pd.DataFrame({"timestamp": self.dates, "wtd_cm": wtd_values})