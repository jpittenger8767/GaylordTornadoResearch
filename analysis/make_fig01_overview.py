"""Figure 1 template: study domain map with radar sites, storm track, and Gaylord.
Every figure script saves a vector PDF into figures/."""
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from config import DOMAIN, GAYLORD, FIGS

def main():
    fig = plt.figure(figsize=(6, 5))
    ax = plt.axes(projection=ccrs.PlateCarree())
    ax.set_extent([DOMAIN[2], DOMAIN[3], DOMAIN[0], DOMAIN[1]])
    ax.add_feature(cfeature.LAND, facecolor="0.95")
    ax.add_feature(cfeature.LAKES, edgecolor="k", linewidth=0.5)
    ax.add_feature(cfeature.STATES, linewidth=0.5)
    ax.plot(GAYLORD[1], GAYLORD[0], "r*", ms=12, label="Gaylord")
    ax.legend(loc="lower left")
    fig.savefig(FIGS / "fig01_overview.pdf", bbox_inches="tight")

if __name__ == "__main__":
    main()
