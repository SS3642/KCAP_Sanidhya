# Week 3 data

| File | Used by | Source |
|---|---|---|
| `cepheid.csv` | `02_variable_stars_lomb_scargle.ipynb` | GROWTH School 2019 *Light Curve Analysis* module (AAVSO V band data) |
| `asteroid1.csv` | `02_variable_stars_lomb_scargle.ipynb` | same module, asteroid 1856 Ruzena |
| `simulated_transit_1000pts.csv` | `01_simulated_transit_bls.ipynb` | workshop assignment file |
| `*_demo.csv` | both notebooks (fallback) | synthetic, made by `scripts/make_demo_data.py` |

## Getting the GROWTH files

1. Open <https://www.growth.caltech.edu/growth-astro-school-2019-resources.html>
2. Click **Download** under *Analysis Methods for Lightcurves of Variable Stars*
3. From the repository root run `python scripts/get_data.py --growth <downloaded file or folder>`

The module also contains `asteroid2.csv` (4404 Enirac) and a Delta Scuti star for extra practice.

The notebooks always prefer the real files and fall back to the `*_demo.csv` files, which are clearly labelled as synthetic in every plot and table.
