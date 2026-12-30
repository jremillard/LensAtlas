"""Endoscope relay lens that adds pincushion distortion, NA 0.09, table 4. Optiland 0.7.1.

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
DISTANCE = 4.3  # of the object

ROWS = [  # radius, thickness, index
    (-24.8, 0.98, 1.5343),  # 1
    (8.02, 3.91, 1.7206),
    (-42.6, 25.44, None),
    (34.06, 3.91, 1.6734),
    (-34.06, 0.85, None),  # 5
    (9.065, 2.56, 1.6734),
    (INF, 3.48, 1.7343),
    (5.855, 2.18, None),
    (-5.855, 3.48, 1.7343),
    (INF, 2.56, 1.6734),  # 10
    (-9.065, 3.91, None),
    (34.06, 3.91, 1.6743),
    (-34.06, 28.98, None),
    (12.32, 1.17, 1.748),
    (5.11, 3.71, 1.5421),  # 15
    (-146.0, 4.67, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5625488A/table-4")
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
