# Week 2: TESS Transit of WASP-100 b

Workshop session *Time Series Analysis: Catching Shadows of Distant Worlds* (23 December 2025).

**Notebook:** [`tess_transit_wasp100.ipynb`](tess_transit_wasp100.ipynb) | **Data:** see [`data/README.md`](data/README.md)

## Pipeline

1. Load the TESS Sector 1 target pixel file of WASP-100 (TIC 38846515)
2. Aperture photometry, then Pixel Level Decorrelation (PLD) to remove pointing systematics
3. Box Least Squares (BLS) period search, with an odd/even depth check
4. Synthetic transits with `batman` and a parameter exploration grid
5. Full `batman` model fit to the folded TESS data ($R_p/R_*$, $a/R_*$, $i$)
6. Derived $b$, $T_{14}$, $\rho_*$, $R_p$ and a comparison table with Hellier et al. (2014)

## Results

| Quantity | This project | Literature (Hellier et al. 2014) |
|---|---|---|
| Orbital period (BLS) | 2.8493 d | 2.849375 d |
| Transit duration | about 0.16 d | 0.160 d |

The fitted $R_p/R_*$, $a/R_*$, $i$, $b$, $\rho_*$ and $R_p$ are printed in Section 6 of the notebook, which also saves the fit plot to `figures/04_batman_fit.png`.

> **Data not included.** Download the TESS file (see [`data/README.md`](data/README.md)) and run the notebook to reproduce every number and plot.

| PLD corrected light curve | BLS periodogram and fold |
|---|---|
| ![](figures/01_raw_vs_pld.png) | ![](figures/02_bls_periodogram_and_fold.png) |

![batman parameter exploration](figures/03_batman_parameter_exploration.png)

## Implementation notes

* One relative data path, with an automatic MAST download if the file is missing
* Raw and PLD corrected light curves are cleaned independently (`remove_nans`, `normalize`), so cadences never get misaligned
* BLS runs on normalised floats with per point errors, so the depth is a true fraction
* Empty phase bins are `NaN`, never zero
