# Week 4 data

These files come with the GROWTH Astronomy School 2019 *Image Subtraction* module
(Fremling, Andreoni and Hummels).

## Getting them

1. Open <https://www.growth.caltech.edu/growth-astro-school-2019-resources.html>
2. Click **Download** under *Image Subtraction*
3. From the repository root run:

```bash
python scripts/get_data.py --growth ~/Downloads/<the downloaded file>.tar.gz
```

## Files

| File | Purpose |
|---|---|
| `refimg_i.fits` | deep reference (template) image, i band |
| `20120419094409p.fits` | science image taken on 2012-04-19 that contains the supernova |
| `config.swarp` | SWarp resampling configuration |
| `prepsfex.sex` | SExtractor configuration (catalogue for PSFEx) |
| `prepsfex.param` | SExtractor output columns (must include `VIGNET`, `X_WORLD`, `Y_WORLD`, `FLUX_AUTO`) |
| `psfex_conf.psfex` | PSFEx configuration |
| `*.conv` / `*.nnw` | detection filter files, if the SExtractor config refers to them |

FITS files are listed in `.gitignore`, so they stay on your machine. Everything the notebook produces
goes to `../processed/`, which is also ignored.
