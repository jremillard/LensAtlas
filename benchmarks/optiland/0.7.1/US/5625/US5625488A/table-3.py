"""Endoscope relay lens that adds pincushion distortion, NA 0.09, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4.26  # of the object

ROWS = [  # radius, thickness, index
    (-26.5, 0.97, 1.5343),  # 1
    (7.64, 3.87, 1.7206),
    (-56.1, 26.85, None),
    (33.26, 4.17, 1.6734),
    (-33.26, 0.82, None),  # 5
    (8.983, 2.84, 1.6734),
    (INF, 3.08, 1.7343),
    (5.827, 2.76, None),
    (-5.827, 3.08, 1.7343),
    (INF, 2.84, 1.6734),  # 10
    (-8.983, 3.74, None),
    (33.26, 4.17, 1.6734),
    (-33.26, 27.09, None),
    (51.7, 3.87, 1.5498),
    (-5.66, 0.97, 1.748),  # 15
    (-15.4, 4.62, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5625488A/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
