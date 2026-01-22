"""Create small synthetic stand in data so the Week 3 notebooks run without the original files.

The real assignment files (simulated_transit_1000pts.csv, cepheid.csv, asteroid.csv) take priority.
These demo files are clearly named *_demo.csv and are only a fallback for testing the code.

Usage (from the repository root):
    python scripts/make_demo_data.py
"""

from pathlib import Path  # portable paths

import numpy as np  # random numbers and maths
import pandas as pd  # writing CSV files

OUT_DIR = Path(__file__).resolve().parent.parent / "week3_period_finding" / "data"  # target folder
RNG = np.random.default_rng(42)  # fixed seed so every run gives the same files


def box_transit(t, period, t0, duration, depth):
    """Flux of a simple box shaped transit with smooth 10 percent ingress and egress."""
    x = np.abs((t - t0 + 0.5 * period) % period - 0.5 * period)  # distance in days from the nearest mid transit
    edge = 0.1 * duration  # length of ingress and egress
    inside = np.clip((0.5 * duration - x) / edge, 0.0, 1.0)  # 0 outside, 1 in the flat bottom, linear on the edges
    return 1.0 - depth * inside  # dimmed flux


def make_transit():
    """1000 points over 30 days with a 3.2 d, 1 percent deep transit and 1500 ppm noise."""
    t = np.sort(RNG.uniform(0.0, 30.0, 1000))  # irregular time stamps in days
    flux = box_transit(t, period=3.2, t0=0.7, duration=0.12, depth=0.010)  # noiseless signal
    flux = 1000.0 * (flux + RNG.normal(0.0, 0.0015, t.size))  # add noise and an arbitrary flux unit
    return pd.DataFrame({"time_days": t, "flux": flux})  # same column names as the assignment


def make_cepheid():
    """Sawtooth like Cepheid in magnitudes: 300 points over 200 days, period 7.5 d."""
    t = np.sort(RNG.uniform(0.0, 200.0, 300))  # uneven sampling
    ph = (t / 7.5) % 1.0  # pulsation phase
    shape = np.where(ph < 0.3, ph / 0.3, 1.0 - (ph - 0.3) / 0.7)  # fast rise for 30 percent, slow decline after
    mag = 5.0 - 0.6 * shape + RNG.normal(0.0, 0.03, t.size)  # brighter means smaller magnitude
    return pd.DataFrame({"time": t, "mag": mag, "mag_err": np.full(t.size, 0.03)})  # with an error column


def make_asteroid():
    """Double peaked asteroid in magnitudes: 250 points over 5 nights, rotation 0.30 d (7.2 h)."""
    nights = [RNG.uniform(n, n + 0.3, 50) for n in range(5)]  # 50 points in a 7 hour window each night
    t = np.sort(np.concatenate(nights))  # all observation times
    ph = 2 * np.pi * t / 0.30  # rotation angle
    mag = 15.8 + 0.30 * np.cos(2 * ph) + 0.05 * np.cos(ph) + RNG.normal(0.0, 0.03, t.size)  # two maxima, slightly unequal
    return pd.DataFrame({"time": t, "mag": mag})  # no error column


def main():
    """Write the three demo files."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)  # make sure the folder exists
    files = {  # file name mapped to its generator
        "simulated_transit_demo.csv": make_transit,  # transit search demo
        "cepheid_demo.csv": make_cepheid,  # Lomb-Scargle demo 1
        "asteroid_demo.csv": make_asteroid,  # Lomb-Scargle demo 2
    }  # end of dictionary
    for name, make in files.items():  # build each file
        path = OUT_DIR / name  # destination
        make().to_csv(path, index=False)  # save without the pandas index
        print(f"wrote {path}")  # progress message


if __name__ == "__main__":  # run only when called as a script
    main()  # create the files
