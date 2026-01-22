"""Put every data file the notebooks need into the right data/ folder.

Week 2  : downloads the WASP-100 TESS pixel file from MAST (needs internet, about a minute).
Week 3B : extracts cepheid.csv and asteroid1.csv from the GROWTH "Light Curve Analysis" module archive.
Week 4  : extracts the images and AstrOmatic configs from the GROWTH "Image Subtraction" module archive.

Get the GROWTH archives (free) from https://www.growth.caltech.edu/growth-astro-school-2019-resources.html
by clicking "Download" under "Image Subtraction" and under "Analysis Methods for Lightcurves of Variable Stars".

Usage (from the repository root):
    python scripts/get_data.py --tess
    python scripts/get_data.py --growth ~/Downloads/image_subtraction.tar.gz ~/Downloads/light_curve_analysis.tar.gz
    python scripts/get_data.py --tess --growth ~/Downloads/*.tar.gz
"""

import argparse  # command line options
import io  # in memory bytes for nested archives
import tarfile  # .tar.gz archives
import zipfile  # .zip archives, in case the browser re-packs the download
from pathlib import Path  # portable paths

ROOT = Path(__file__).resolve().parent.parent  # repository root
WEEK2_DATA = ROOT / "week2_tess_transits" / "data"  # TESS file goes here
WEEK3_DATA = ROOT / "week3_period_finding" / "data"  # light curve CSVs go here
WEEK4_DATA = ROOT / "week4_image_subtraction" / "data"  # images and configs go here


def destination(member_path):
    """Return the data folder for a file inside a GROWTH archive, or None to skip it."""
    parts = Path(member_path).parts  # split the archive path into folders
    if "data" not in parts:  # only files inside a module's data/ folder are needed
        return None  # skip notebooks, READMEs and solutions
    if Path(member_path).name.lower().startswith("readme"):  # never overwrite this repo's data/README.md
        return None  # skip it
    lowered = member_path.lower()  # case insensitive matching
    if "image_subtraction" in lowered:  # the Week 4 module
        return WEEK4_DATA  # images and configs
    if "light_curve" in lowered:  # the Week 3 variable star module
        return WEEK3_DATA  # CSV light curves
    return None  # some other module of the Download ALL bundle


def save(name, data, folder):
    """Write bytes to folder/name and report it."""
    folder.mkdir(parents=True, exist_ok=True)  # create the folder if needed
    target = folder / name  # full output path
    target.write_bytes(data)  # write the file
    print(f"  saved {target.relative_to(ROOT)}  ({len(data) / 1e6:.2f} MB)")  # progress line
    return 1  # one file written


def extract_tar(fileobj, label):
    """Copy the needed files out of a tar archive; nested archives are opened recursively."""
    count = 0  # files written from this archive
    with tarfile.open(fileobj=fileobj, mode="r:*") as tar:  # auto detect gzip or plain tar
        for member in tar:  # walk every entry
            if not member.isfile():  # skip folders and links
                continue  # next entry
            name = member.name  # path inside the archive
            if name.endswith((".tar.gz", ".tgz", ".tar")):  # a module archive inside the ALL bundle
                count += extract_tar(io.BytesIO(tar.extractfile(member).read()), name)  # recurse into it
                continue  # next entry
            folder = destination(name)  # where this file belongs
            if folder is not None:  # it is a needed data file
                count += save(Path(name).name, tar.extractfile(member).read(), folder)  # write it
    return count  # total written


def extract_zip(path):
    """Same as extract_tar but for a .zip archive."""
    count = 0  # files written
    with zipfile.ZipFile(path) as zf:  # open the zip
        for name in zf.namelist():  # walk every entry
            if name.endswith("/"):  # skip folders
                continue  # next entry
            if name.endswith((".tar.gz", ".tgz", ".tar")):  # nested tar inside the zip
                count += extract_tar(io.BytesIO(zf.read(name)), name)  # recurse into it
                continue  # next entry
            folder = destination(name)  # where this file belongs
            if folder is not None:  # needed file
                count += save(Path(name).name, zf.read(name), folder)  # write it
    return count  # total written


def copy_folder(folder):
    """Copy needed files from an already unpacked module folder (Safari unpacks downloads automatically)."""
    count = 0  # files written
    for file in sorted(folder.rglob("*")):  # every file below the folder
        if not file.is_file():  # skip sub folders
            continue  # next entry
        if file.name.endswith((".tar.gz", ".tgz", ".tar")):  # an archive inside the folder
            with open(file, "rb") as fh:  # open it as bytes
                count += extract_tar(fh, str(file))  # extract from it
            continue  # next entry
        target_folder = destination(str(file))  # decide using the full path, which includes the module name
        if target_folder is not None:  # needed file
            count += save(file.name, file.read_bytes(), target_folder)  # write it
    return count  # total written


def get_growth(archives):
    """Extract data from every GROWTH archive (or unpacked folder) given on the command line."""
    for archive in archives:  # each downloaded file or folder
        path = Path(archive).expanduser().resolve()  # allow ~ and relative paths
        print(f"Reading {path}")  # progress line
        if not path.exists():  # typo or wrong folder
            print("  not found, skipping")  # explain
            continue  # next path
        if path.is_dir():  # already unpacked by the browser
            n = copy_folder(path)  # copy from the folder
        elif zipfile.is_zipfile(path):  # zip archive
            n = extract_zip(path)  # extract from the zip
        else:  # assume tar or tar.gz
            with open(path, "rb") as fh:  # open as bytes
                n = extract_tar(fh, str(path))  # extract from the tar
        print(f"  {n} data files extracted" if n else "  no GROWTH data files found in this archive")  # summary


def get_tess():
    """Download the WASP-100 Sector 1 target pixel file into week2_tess_transits/data/."""
    import lightkurve as lk  # imported here so the GROWTH step works without lightkurve
    print("Searching MAST for TIC 38846515, Sector 1, 2 minute cadence ...")  # progress line
    search = lk.search_targetpixelfile("TIC 38846515", mission="TESS", sector=1, exptime=120)  # query MAST
    tpf = search.download(download_dir=str(WEEK2_DATA))  # download into the cache folder
    cached = Path(tpf.path)  # where lightkurve stored it (inside a mastDownload/ sub folder)
    target = WEEK2_DATA / cached.name  # flat path the notebook looks for
    if cached != target:  # move it next to the notebook's data/ README
        target.write_bytes(cached.read_bytes())  # copy the bytes
    print(f"  saved {target.relative_to(ROOT)}")  # progress line


def main():
    """Parse options and run the requested steps."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)  # CLI
    parser.add_argument("--tess", action="store_true", help="download the Week 2 TESS file from MAST")  # option 1
    parser.add_argument("--growth", nargs="+", metavar="ARCHIVE", help="GROWTH module .tar.gz / .zip files, or folders the browser already unpacked")  # option 2
    args = parser.parse_args()  # read the command line
    if not (args.tess or args.growth):  # nothing requested
        parser.print_help()  # show usage
        return  # stop
    if args.growth:  # unpack GROWTH archives
        get_growth(args.growth)  # Weeks 3B and 4
    if args.tess:  # download TESS data
        get_tess()  # Week 2


if __name__ == "__main__":  # run only when called as a script
    main()  # entry point
