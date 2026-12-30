"""Projection lens, 11 elements, 58.862 mm, f/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (93.256, 2.0, 1.70557),  # 1
    (49.921, 16.5, None),
    (-1601.424, 6.8, 1.76168),
    (-129.048, 0.3, None),
    (71.798, 2.0, 1.7469),  # 5
    (36.504, 35.69, None),
    (-38.887, 2.0, 1.7469),
    (-63.978, 0.3, None),
    (334.693, 9.75, 1.51977),
    (-46.609, 0.54, None),  # 10
    (107.775, 2.0, 1.6966),
    (22.829, 8.0, 1.60718),
    (57.573, 68.35, None),
    (-147.456, 2.0, 1.79192),
    (335.277, 8.5, 1.51825),  # 15
    (-66.175, 0.32, None),
    (-301.023, 7.0, 1.48915),
    (-91.04, 0.21, None),
    (2681.391, 8.5, 1.48915),
    (-102.594, 169.494893, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539579A/table-5")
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
print(json.dumps(out))
