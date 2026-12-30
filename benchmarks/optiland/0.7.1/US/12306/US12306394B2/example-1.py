"""Endoscope objective, 4 elements, 1 mm, f/4.2523. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it
DISTANCE = 18.8213  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.0359, 1.7682),  # 1
    (INF, 0.3227, 1.883),
    (0.8281, 0.6005, None),
    (3.8216, 1.8642, 1.67003),
    (-1.5344, 0.0896, None),  # 5
    (INF, 0.0538, None),
    (INF, 1.0755, 1.521),
    (INF, 0.2151, None),
    (2.8071, 1.2727, 1.72916),
    (-1.3265, 0.4123, 1.92286),  # 10
    (-3.7374, 0.5859, None),
    (INF, 0.5915, 1.51633),
    (INF, 0.0179, 1.513),
    (INF, 0.717, 1.61062),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12306394B2/example-1")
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
