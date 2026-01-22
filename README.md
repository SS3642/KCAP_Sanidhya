# KCAP: Exoplanet Transits, Variable Stars and Transient Detection

**Sanidhya Saraf** | KCAP project | December 2025 to January 2026

A four week hands on project in time domain astronomy: from the theory of exoplanet detection, to finding
a hot Jupiter in real NASA TESS data, to measuring periods of variable stars, to discovering a supernova
with difference imaging.

**Full write up:** [`report/KCAP_Project_Report.pdf`](report/KCAP_Project_Report.pdf)

---

## Roadmap

| Week | Topic | Main notebook | Key result |
|---|---|---|---|
| [1](week1_exoplanet_theory/) | Exoplanet detection theory | [Report PDF](week1_exoplanet_theory/Exoplanetary_Astrophysics_Report.pdf) | Summary of RV, astrometry, transits, timing, microlensing, imaging |
| [2](week2_tess_transits/) | TESS transit of WASP-100 b | [`tess_transit_wasp100.ipynb`](week2_tess_transits/tess_transit_wasp100.ipynb) | $P = 2.8493$ d from BLS (literature 2.849375 d) |
| [3](week3_period_finding/) | Period finding: BLS and Lomb-Scargle | [`01_simulated_transit_bls.ipynb`](week3_period_finding/01_simulated_transit_bls.ipynb), [`02_variable_stars_lomb_scargle.ipynb`](week3_period_finding/02_variable_stars_lomb_scargle.ipynb) | Transit $P = 3.269$ d, $R_p/R_* = 0.095$; Cepheid $P = 10.15$ d; asteroid 1856 Ruzena $P_{rot} = 5.95$ h (published 5.9601 h) |
| [4](week4_image_subtraction/) | Supernova discovery by image subtraction | [`image_subtraction.ipynb`](week4_image_subtraction/image_subtraction.ipynb) | Supernova recovered in the difference image |

<p align="center">
  <img src="week2_tess_transits/figures/03_bls_periodogram_and_fold.png" width="45%">
  <img src="week4_image_subtraction/figures/06_final_difference_image.png" width="40%">
</p>

## Repository layout

```
KCAP_Sanidhya/
├── README.md                     <- you are here
├── requirements.txt              <- Python packages
├── report/
│   ├── KCAP_Project_Report.pdf   <- project report
│   ├── KCAP_Project_Report.tex   <- LaTeX source
│   └── figures/
├── week1_exoplanet_theory/
│   └── Exoplanetary_Astrophysics_Report.pdf
├── week2_tess_transits/
│   ├── tess_transit_wasp100.ipynb
│   ├── data/                     <- TESS FITS file (downloaded, not committed)
│   └── figures/
├── week3_period_finding/
│   ├── 01_simulated_transit_bls.ipynb
│   ├── 02_variable_stars_lomb_scargle.ipynb
│   ├── data/                     <- CSV light curves (+ synthetic demo files)
│   └── figures/
├── week4_image_subtraction/
│   ├── image_subtraction.ipynb
│   ├── data/                     <- FITS images and AstrOmatic configs (not committed)
│   └── figures/
└── scripts/
    ├── get_data.py               <- downloads / unpacks all real data
    └── make_demo_data.py         <- builds the synthetic Week 3 demo CSVs
```

Each week folder has its own `README.md` with the method, results and implementation notes.

## Quick start

```bash
git clone https://github.com/SS3642/KCAP_Sanidhya.git
cd KCAP_Sanidhya
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

## Data availability

The data files are **not included in this repository** (large FITS images and third party datasets).
The notebooks are complete and tested; download the data as described below and run them to reproduce the results.
The results and figures in this README come from the project runs.

## Getting the data

All data is public. One script puts every file in the right folder.

| Week | Data | How to get it |
|---|---|---|
| 2 | TESS Sector 1 pixel file of WASP-100 | `python scripts/get_data.py --tess` (or just run the notebook, it downloads automatically) |
| 3A | Simulated transit CSV | original lost; the notebook runs on the bundled synthetic `simulated_transit_demo.csv` |
| 3B | `cepheid.csv`, `asteroid1.csv` | click **Download** under *Analysis Methods for Lightcurves of Variable Stars* on the [GROWTH 2019 resources page](https://www.growth.caltech.edu/growth-astro-school-2019-resources.html), then `python scripts/get_data.py --growth <file>` |
| 4 | Science and reference images, configs | click **Download** under *Image Subtraction* on the same page, then `python scripts/get_data.py --growth <file>` |

Week 4 also needs the AstrOmatic programs `swarp`, `source-extractor` and `psfex` (see [`week4_image_subtraction/README.md`](week4_image_subtraction/README.md)). On Windows, install them inside WSL or with conda.

## Highlights

* A physical `batman` transit fit for WASP-100 b with derived $b$, $T_{14}$, $\rho_*$ and $R_p$, compared with the discovery paper
* Asteroid rotation period from a double peaked light curve ($P_{rot} = 2 \times$ the Lomb-Scargle peak), matching the published 5.9601 h
* Periodograms with false alarm probabilities, odd/even transit depth checks
* Full difference imaging pipeline with sky based star matching and transient sky coordinates
* Portable relative paths, one script to fetch all data, and an explanation comment on every code line

## Tools and references

* [Lightkurve](https://lightkurve.github.io/lightkurve/), [batman](https://lkreidberg.github.io/batman/docs/html/index.html) (Kreidberg 2015), [astropy BLS](https://docs.astropy.org/en/stable/timeseries/bls.html) and [Lomb-Scargle](https://docs.astropy.org/en/stable/timeseries/lombscargle.html)
* Hellier et al. 2014, MNRAS 440, 1982: discovery of WASP-100 b
* GROWTH Astronomy School 2019, *Image Subtraction* and *Light Curve Analysis* modules ([resources page](https://www.growth.caltech.edu/growth-astro-school-2019-resources.html))
* AstrOmatic: [SWarp, SExtractor, PSFEx](https://www.astromatic.net/software/)
