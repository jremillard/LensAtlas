"""Endoscope objective, 5 elements, f/4.358. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.083  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4035, 1.6228),  # 1
    (0.9967, 0.1369, None),
    (2.4904, 1.1222, 1.7725),
    (INF, 0.03, None),
    (INF, 0.3, 1.52134),  # 5
    (INF, 0.11, None),
    (-9.0139, 1.3413, 1.883),
    (-2.0728, 0.1, None),
    (5.6006, 0.8, 1.72916),
    (-1.8931, 0.1027, 1.92286),  # 10
    (-5.2543, 1.5845, None),
    (INF, 0.5, 1.51633),
    (INF, 0.02, 1.51),
    (INF, 0.7, 1.61062),
    (INF, 0.0264, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8715170B2/example-11")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
