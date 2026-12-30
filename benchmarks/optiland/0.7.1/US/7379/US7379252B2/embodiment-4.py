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
DISTANCE = 10.0111  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.883),  # 1
    (0.785, 0.18, None),
    (5.869, 0.78, 1.92286),
    (INF, 0.13, None),
    (-5.301, 0.575, 1.7725),  # 5
    (-0.9, 0.35, None),
    (-8.918, 0.245, 1.92286),
    (2.464, 0.09, None),
    (4.138, 0.805, 1.7725),
    (-1.85, 1.441, None),  # 10
    (INF, 0.5, 1.51633),
    (INF, 0.3, None),
    (INF, 0.3, 1.53113),
    (INF, 0.048412, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7379252B2/embodiment-4")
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
