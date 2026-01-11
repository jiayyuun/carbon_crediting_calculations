import ee
from pyproj import Transformer

ee.Initialize()

class HistoricalSatelliteRetrieval:
    def __init__(self, x, y, start_date='2014-01-01', end_date='2015-12-31'):
        # Coordinate Transformation from Projected (e.g., UTM) to WGS84
        # Note: Ensure EPSG:32748 matches your project's original CRS
        transformer = Transformer.from_crs("EPSG:32748", "EPSG:4326")
        self.lat, self.lon = transformer.transform(x, y)
        
        # Define the 1km x 1km Polygon
        self.roi = ee.Geometry.Point([self.lon, self.lat]).buffer(500).bounds()
        self.start = start_date
        self.end = end_date

    def get_land_cover_landsat(self):
        """1. Monitoring Land Cover Changes (Landsat 8)"""
        return ee.ImageCollection("LANDSAT/LC08/C02/T1_L2") \
            .filterBounds(self.roi) \
            .filterDate(self.start, self.end) \
            .filter(ee.Filter.lt('CLOUD_COVER', 20)) \
            .median().clip(self.roi)

    def get_vegetation_strata_alos(self):
        """2. Vegetation Stratification (ALOS-2 PALSAR L-Band)"""
        # Using the Global PALSAR-2/PALSAR Forest/Non-Forest Mosaic
        return ee.ImageCollection("JAXA/ALOS/PALSAR/YEARLY/SAR_EPOCH") \
            .filterBounds(self.roi) \
            .filterDate('2014-01-01', '2015-12-31') \
            .mean().clip(self.roi)

    def get_fire_and_burn_scar(self):
        """3. Fire Monitoring and Measurement (MODIS & Landsat)"""
        # Captures the 2015 El Niño fire peaks
        return ee.ImageCollection("MODIS/061/MCD64A1") \
            .filterBounds(self.roi) \
            .filterDate(self.start, self.end) \
            .max().clip(self.roi)

    def get_subsidence_baseline(self):
        """4. Peat Subsidence Baseline Elevation"""
        return ee.Image("USGS/SRTMGL1_003").clip(self.roi)

    def pull_all_historical_layers(self):
        """Aggregates data for the Phase 2 & 3 scripts."""
        return {
            "land_cover": self.get_land_cover_landsat(),
            "vegetation": self.get_vegetation_strata_alos(),
            "fire_map": self.get_fire_and_burn_scar(),
            "elevation": self.get_subsidence_baseline()
        }