"""Endoscope objective, 9 elements, 1 mm, f/3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.49, 1.883),  # 1
    (1.812, 0.79, None),
    (INF, 0.84, 1.521),
    (INF, 0.34, None),
    (-4.881, 0.56, 1.883),  # 5
    (1.866, 2.13, 1.84666),
    (77.332, 0.47, None),
    (2.01, 0.81, 1.48749),
    (2.149, 1.43, None),
    (3.354, 1.13, 1.64769),  # 10
    (-1.665, 0.32, 2.0033),
    (-9.987, 0.04, None),
    (INF, 0.56, None),
    (512.363, 0.95, 1.69895),
    (-3.552, 0.36, None),  # 15
    (9.128, 0.94, 1.48749),
    (-2.18, 0.39, 1.92286),
    (-4.093, 4.59, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12393014B2/embodiment-2")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
