from sklearn.linear_model import LinearRegression
import numpy as np

class PeatAIModel:
    """
    Phase 2: Bridging Heatmap Subsidence to Water Table Depth (WTD).
    Science: In drained peatlands, subsidence is a proxy for carbon loss.
    """
    def __init__(self):
        self.regressor = LinearRegression()
        
    def correlate_heatmap_to_wtd(self, heatmap_subsidence_values, sensor_wtd_values):
        """
        Calibrates the model using historical PeatGuard-v2 data.
        - X (Feature): Subsidence Rate from your 2014-2015 heatmaps (cm/year).
        - y (Target): Simulated/Placeholder WTD (cm).
        """
        # Reshaping for sklearn requirements
        X = np.array(heatmap_subsidence_values).reshape(-1, 1)
        y = np.array(sensor_wtd_values)
        
        self.regressor.fit(X, y)
        print(f"AI Model Calibrated: Coefficient of correlation established.")

    def predict_wtd_from_subsidence(self, subsidence_value):
        """
        Uses the trained linear model to estimate what the WTD likely was 
        at any given pixel on your heatmap.
        """
        input_val = np.array([[subsidence_value]])
        predicted_wtd = self.regressor.predict(input_val)
        return predicted_wtd[0]

    def estimate_rewetted_subsidence(self, actual_subsidence):
        """
        Predicts the 'Project Scenario': How much subsidence would remain 
        if the area were successfully rewetted (e.g., to -10cm).
        """
        # Science: Rewetting typically stops 85% of oxidation-based subsidence.
        # The remaining 15% is usually attributed to physical consolidation.
        return actual_subsidence * 0.15