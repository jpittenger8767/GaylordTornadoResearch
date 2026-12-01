"""Download HRRR analyses (fxx=0) and forecasts for the event using Herbie.
Untested starting point: check the Herbie docs for current search strings."""
from herbie import Herbie

def get(run_time, fxx=0, product="sfc", search="CAPE|CIN"):
    H = Herbie(run_time, model="hrrr", product=product, fxx=fxx)
    return H.xarray(search)

if __name__ == "__main__":
    ds = get("2022-05-20 19:00")   # TODO: loop over run times and forecast hours
    print(ds)
