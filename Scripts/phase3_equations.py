class PeatScienceLogic:
    """
    Phase 3: Converting Hydrology and Fire data into Carbon Mass (tCO2e).
    """
    def __init__(self, area_ha=100):
        self.area_ha = area_ha
        # IPCC/Hooijer Standard: 0.91 tCO2/ha/yr for every 1cm of drainage
        self.oxidation_factor = 0.91 
        # Global Warming Potential (GWP) of Methane over 100 years
        self.ch4_gwp = 28.0 
        # Carbon density based on Vegetation Stratification (ALOS PALSAR)
        self.strata_density = {"High Forest": 150, "Low Pole": 80, "Degraded": 20}

    def calculate_soil_emissions(self, wtd_cm):
        """
        Calculates daily soil emissions. 
        Note: We divide by 365 to allow the pipeline to sum daily values for the 2014-15 window.
        """
        # Case A: Drained (Reality in 2014-15)
        if wtd_cm < -10:
            annual_rate = abs(wtd_cm) * self.oxidation_factor * self.area_ha
        
        # Case B: Flooded (Risk of Methane)
        elif wtd_cm > 0:
            # Assumes 2.0 tCH4/ha/yr penalty converted to CO2 equivalent
            annual_rate = 2.0 * self.ch4_gwp * self.area_ha 
            
        # Case C: Ideal Rewetted (Target Scenario)
        else:
            annual_rate = 2.0 * self.area_ha # Baseline minimal decomposition
            
        return annual_rate / 365

    def calculate_fire_emissions(self, burn_area_ha, stratum_type):
        """
        Calculates massive carbon spikes from the 2015 El Niño fires.
        """
        # Above-ground Biomass (AGB) loss based on Stratification
        biomass_loss = self.strata_density.get(stratum_type, 20) * burn_area_ha
        
        # Below-ground Peat Combustion (Direct burning of the soil)
        # 300 tCO2e/ha is a conservative standard for a single peat fire event
        peat_fire_loss = 300 * burn_area_ha 
        
        return biomass_loss + peat_fire_loss