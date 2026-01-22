# Week 2 data

| File | What it is |
|---|---|
| `tess2018206045859-s0001-0000000038846515-0120-s_tp.fits` | TESS Sector 1 target pixel file of WASP-100 (TIC 38846515), 2 minute cadence |

FITS files are listed in `.gitignore`, so they are not pushed to GitHub.

**Option 1 (one command, from the repository root):** `python scripts/get_data.py --tess`

**Option 2 (automatic):** do nothing. The notebook downloads the file from MAST the first time it runs and caches it here.

**Option 3 (manual):** copy the file you used in Colab (from Google Drive) into this folder.

**Option 4 (Python):**

```python
import lightkurve as lk  # TESS data tools
search = lk.search_targetpixelfile("TIC 38846515", mission="TESS", sector=1, exptime=120)  # find the 2 min TPF
search.download(download_dir="data")  # save it here
```
