"""Endoscope objective that looks backwards, 7 elements, 0.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.015  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.762, 0.25, 2.17),  # 1
    (0.625, 0.29, None),
    (4.745, 0.25, 2.0033),
    (0.427, 0.5, None),
    (INF, 0.4, None),  # 5
    (-1.131, 0.5, 1.883),
    (-1.041, 0.05, None),
    (INF, 0.65, 1.64769),
    (-1.425, 0.05, None),
    (INF, 0.6, 1.518),  # 10
    (INF, 0.05, None),
    (1.8, 0.88, 1.72916),
    (-1.122, 0.3, 1.92286),
    (1.122, 0.6, 1.883),
    (13.117, 0.24, None),  # 15
    (INF, 0.5, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.5, 1.51633),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8331041B2/example-1")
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
