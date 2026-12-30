"""Endoscope objective, 5 elements, 1.2 mm, f/8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.06  # no value depends on it
DISTANCE = 9.96948  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.394, 1.883),  # 1
    (0.932, 0.19, None),
    (2.677, 0.73, 1.92286),
    (INF, 0.05, None),
    (-1.614, 0.716, 1.7725),  # 5
    (-0.88, 0.22, None),
    (-8.207, 0.24, 1.92286),
    (3.29, 0.04, None),
    (4.507, 0.93, 1.72916),
    (-1.624, 0.5, None),  # 10
    (INF, 1.0, 1.51633),
    (INF, 0.842, None),
    (INF, 0.3, 1.53113),
    (INF, 0.054259, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7379252B2/embodiment-3")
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
