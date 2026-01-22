# Week 4: Finding a Supernova with Image Subtraction

Based on the GROWTH Astronomy School *Image Subtraction* module (C. Fremling, I. Andreoni, C. Hummels).

**Notebook:** [`image_subtraction.ipynb`](image_subtraction.ipynb) | **Data:** see [`data/README.md`](data/README.md)

## Pipeline

| Step | Tool |
|---|---|
| Align science and reference onto one grid | SWarp |
| Sky background removal (sources masked, sigma clipped) | `photutils.Background2D` |
| PSF model of each image | SExtractor + PSFEx |
| Cross convolution so both share one PSF | `scipy.signal.convolve` (FFT) |
| Sub pixel registration | `image_registration.chi2_shift` |
| Flux scale from matched stars | SExtractor + `astropy` sky matching |
| Difference image, transient position in RA/Dec | `astropy.wcs` |
| Bonus: HOTPANTS, and one sided convolution | |

> **Data not included.** Download the GROWTH *Image Subtraction* module as described in [`data/README.md`](data/README.md) and run the notebook to reproduce the results below.

## Requirements

* Python packages from [`../requirements.txt`](../requirements.txt)
* AstrOmatic tools on the `PATH`: `swarp`, `source-extractor` (or `sex`), `psfex`
  * Ubuntu: `sudo apt install swarp source-extractor psfex`
  * conda: `conda install -c conda-forge astromatic-swarp astromatic-source-extractor astromatic-psfex`

## Results

| Quantity | Value |
|---|---|
| Residual offset after SWarp | dx = 0.56 px, dy = 0.08 px |
| Flux scale $F_{sci}/F_{ref}$ | 3.38 |
| Transient | supernova recovered as a point source next to the host galaxy core |

| Naive subtraction | Final difference image |
|---|---|
| ![](figures/03_naive_subtraction.png) | ![](figures/06_final_difference_image.png) |

## Implementation notes

* Program check with `shutil.which`, accepting alternative names (`sex`, `source-extractor`, `SWarp`)
* Inputs in `data/` are never modified; every product goes to `processed/` with an explicit name and its WCS header
* One `measure_psf()` function with a unique catalogue per image
* Sub pixel shift measured between the two cross convolved images
* Star matching on the sky within 1.5 arcsec, clean flags only, sigma clipped flux ratio
* Bonus one sided convolution uses a regularised, unit sum matching kernel and `sci - scale*ref`
