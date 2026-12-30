"""Projection lens, 8 elements, 100 mm, f/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.221333, -3.84252e-07, -2.09954e-11, -9.24327e-15, -9.51486e-19),
    3: (-0.0147879, 4.54389e-07, -9.43218e-11, 4.75584e-14, -6.68362e-18),
    11: (-0.0135108, 8.36081e-07, -9.6864e-11, 3.42831e-13, -2.38327e-16),
    12: (0.00419686, 7.9969e-07, -5.70252e-10, 1.03149e-12, -3.95263e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (213.21, 6.43, 1.49953),  # 1
    (892.86, 31.93, None),
    (-96.444, 5.71, 1.49953),
    (-99.207, 14.3, None),
    (394.3, 22.64, 1.59143),  # 5
    (-72.15, 2.5, 1.72311),
    (-642.64, 1.5, None),
    (69.686, 20.29, 1.59143),
    (-751.857, 24.04, None),
    (636.07, 5.0, 1.49953),  # 10
    (-587.77, 31.97, None),
    (-39.576, 3.0, 1.49217),
    (INF, 3.79, None),
    (INF, 12.19, 1.54),
    (INF, 0.5344374, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4976525A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
