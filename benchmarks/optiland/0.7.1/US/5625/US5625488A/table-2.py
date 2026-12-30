"""Endoscope relay lens that adds pincushion distortion, NA 0.07, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 7.63  # of the object

ROWS = [  # radius, thickness, index
    (-660.0, 4.8, 1.7923),  # 1
    (-7.12, 1.62, 1.5848),
    (INF, 33.05, None),
    (33.2, 4.87, 1.6864),
    (-7.12, 3.25, 1.7462),  # 5
    (-24.52, 30.18, None),
    (21.25, 1.62, 1.7923),
    (5.54, 5.6, 1.5821),
    (-21.25, 7.31, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5625488A/table-2")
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
