# Week 3: Period Finding (BLS and Lomb-Scargle)

Two problems that both come down to finding the right period.

| Notebook | Data | Method |
|---|---|---|
| [`01_simulated_transit_bls.ipynb`](01_simulated_transit_bls.ipynb) | `simulated_transit_1000pts.csv` | Box Least Squares |
| [`02_variable_stars_lomb_scargle.ipynb`](02_variable_stars_lomb_scargle.ipynb) | `cepheid.csv`, `asteroid1.csv` | Lomb-Scargle |

Data files: see [`data/README.md`](data/README.md). The Cepheid and asteroid light curves come from the GROWTH School 2019 *Light Curve Analysis* module (`python scripts/get_data.py --growth <archive>`). Synthetic `*_demo.csv` files are included so both notebooks also run out of the box.

## Part A: simulated transit

| Quantity | Result |
|---|---|
| Period | 3.26867 d |
| Epoch $T_0$ | 0.50570 d |
| Fractional dimming | 0.009067 (0.907 %) |
| $R_p/R_*$ | 0.0952 |
| $R_p$ if the host is Sun like | about 10.4 $R_\oplus$ (0.93 $R_J$), a hot Jupiter |

![](figures/02_simulated_transit_periodogram.png)

## Part B: periodic variables

| Object | Lomb-Scargle peak | Adopted period | Note |
|---|---|---|---|
| Cepheid (AAVSO V band) | 10.148 d | **10.148 d** | one maximum per pulsation cycle |
| Asteroid 1856 Ruzena | 0.1239 d (2.97 h) | **0.2478 d (5.95 h)** | double peaked, so $P_{rot} = 2 \times$ peak; published **5.9601 h** (Minor Planet Bulletin 2018) |

> **Data not included.** Download the GROWTH module as described in [`data/README.md`](data/README.md) and run the notebook; it saves the folded light curves to `figures/05_cepheid_lomb_scargle.png` and `figures/06_asteroid_ruzena_lomb_scargle.png`.

## Implementation notes

* BLS gets a robust (MAD based) noise estimate as `dy`, so the depth SNR is meaningful
* Folded curves use `NaN` for empty bins and a zoomed y axis
* Lomb-Scargle uses an explicit period range, 20 samples per peak, and reports the false alarm probability
* Magnitude axes are inverted (brighter is up)
