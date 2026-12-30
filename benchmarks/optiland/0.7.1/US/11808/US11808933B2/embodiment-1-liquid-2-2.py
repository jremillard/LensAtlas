"""Immersion microscope objective for many liquids, 18 mm, NA 0.3, embodiment 1, liquid with index 1.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.9  # no value depends on it

ROWS = [  # radius, thickness, index
    (51.674841, 4.0, 1.62004),  # 1
    (487.851219, 0.2, None),
    (13.249922, 5.5, 1.43875),
    (10.444724, 13.702075, None),
    (-21.397265, 3.0, 1.497),  # 5
    (10.353091, 14.556918, None),
    (INF, 6.0, 1.43875),
    (-14.652343, 0.2, None),
    (INF, 6.0, 1.43875),
    (-15.289491, 2.0, 1.51633),  # 10
    (21.774961, 6.0, 1.43875),
    (-38.002712, 0.2, None),
    (32.603371, 6.0, 1.43875),
    (-19.590348, 2.0, 1.51633),
    (-1035.779787, 0.2, None),  # 15
    (35.080215, 4.0, 1.65844),
    (-102.691843, 0.5, None),
    (INF, 4.294315, 1.92286),
    (INF, 28.925643, 1.52),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11808933B2/embodiment-1-liquid-2-2")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
