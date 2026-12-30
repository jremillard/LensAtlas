"""Projection lens, 13 elements, 7.42 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 6.01e-06, -3.09e-09, 9.66e-13, 3.41e-17, -4.61e-20, -2.72e-23, 1.11e-26),
    2: (0.0, 3.8e-06, -2.49e-09, 2.6e-14, -3.53e-16, 3.39e-19, -4.05e-23, -1.12e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (249.568, 5.0, 1.525),  # 1
    (52.506, 4.91, None),
    (60.66, 4.0, 1.62),
    (31.395, 13.14, None),
    (58.75, 3.5, 1.589),  # 5
    (23.883, 19.08, None),
    (68.864, 3.0, 1.589),
    (18.876, 9.81, None),
    (-28.726, 2.2, 1.497),
    (55.919, 2.33, None),  # 10
    (-1471.65, 5.32, 1.762),
    (-43.622, 1.23, None),
    (33.492, 9.11, 1.569),
    (-64.372, 22.67, None),
    (INF, 0.42, None),  # 15
    (40.486, 3.55, 1.569),
    (-14.063, 1.2, 1.883),
    (15.197, 9.0, 1.569),
    (-39.378, 0.36, None),
    (124.773, 1.2, 1.804),  # 20
    (24.776, 3.15, 1.497),
    (-47.457, 0.1, None),
    (51.78, 3.68, 1.497),
    (-20.293, 29.8275, None),
    (INF, 1.05, 1.507),  # 25
    (INF, 1.14594, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7924508B2/example-1")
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
out["f_1_10"] = focal_length(build(ROWS[0:10], first=1))
out["f_16_24"] = focal_length(build(ROWS[15:24], first=16))
print(json.dumps(out))
