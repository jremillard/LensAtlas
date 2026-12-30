"""Telecentric camera lens for fluorescence, magnification 0.1, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = 1260.628  # of the object

ROWS = [  # radius, thickness, index
    (INF, 22.23, None),  # 1
    (INF, 9.779, 1.64906),
    (-578.31, 15.0, None),
    (INF, 4.0, 1.46301),
    (INF, 15.0, None),  # 5
    (107.98, 17.502, 1.65684),
    (-107.98, 9.0, 1.77425),
    (INF, 140.095, None),
    (24.25, 11.195, 1.76779),
    (INF, 3.5, 1.74599),  # 10
    (20.31, 6.5, None),
    (INF, 0.76, 1.52978),
    (INF, 0.94, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808724B2/embodiment-2")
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
out["m"] = magnification(lens)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
