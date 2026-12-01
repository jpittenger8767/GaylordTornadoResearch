"""ERA5 via the Copernicus CDS API. Requires a free account and ~/.cdsapirc key."""
import cdsapi
from config import RAW

def main():
    c = cdsapi.Client()
    out = RAW / "era5"
    out.mkdir(parents=True, exist_ok=True)
    # TODO: fill in variables (pressure levels + single levels), area from config.DOMAIN, hours 12-23 UTC
    raise NotImplementedError("Fill in the request after reading the CDS docs")

if __name__ == "__main__":
    main()
