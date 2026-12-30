"""Endoscope objective that looks backwards, 7 elements, 0.59 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.03  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.302, 0.5, 2.17),  # 1
    (1.25, 0.5, None),
    (8.761, 0.35, 1.883),
    (0.65, 1.36, None),
    (INF, 0.29, None),  # 5
    (INF, 0.62, 1.62328),
    (-2.008, 0.03, None),
    (INF, 0.61, 1.48749),
    (-2.062, 0.15, None),
    (INF, 0.3, 1.518),  # 10
    (INF, 0.04, None),
    (2.489, 1.6, 1.58913),
    (-1.253, 0.4, 1.92286),
    (4.325, 0.65, 1.74397),
    (-4.034, 0.57, None),  # 15
    (INF, 0.03, None),
    (INF, 0.75, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.4, 1.61061),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8331041B2/example-2")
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
