"""Zoom lens, 13 elements, 11.2 to 22.497 mm, f/3.58 to 4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d8, d17, d19, d24
    1: (22.727, 5.582, 2.0, 14.831365),
    2: (9.308, 4.09, 3.492, 19.360841),
    3: (2.942, 2.998, 4.584, 23.874387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00014461, -9.3769e-07, 3.1344e-09, -4.181e-12, 0.0),
    4: (0.0, 0.00012631, -5.6614e-07, -6.8459e-09, 5.935e-11, -1.6255e-13),
    18: (0.0, -3.2174e-05, -2.0885e-06, 5.9134e-08, -9.9951e-10, 0.0),
    19: (0.0, 2.3541e-05, -2.6189e-06, 5.672e-08, -9.4843e-10, 0.0),
    23: (0.0, 6.5771e-05, -2.0583e-07, 9.0618e-09, -2.9595e-11, 0.0),
    24: (0.0, 5.2237e-05, -3.8179e-08, 3.2427e-09, 2.0012e-11, 0.0),
}  # fmt: skip


def rows(d8, d17, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (54.305, 2.0, 1.72916),  # 1
        (17.521, 5.683, None),
        (47.338, 1.7, 1.68893),
        (14.743, 9.761, None),
        (23.672, 4.657, 1.8061),  # 5
        (371.629, 3.323, None),
        (-36.53, 1.3, 1.497),
        (33.346, d8, None),
        (INF, 1.136, None),
        (37.754, 1.354, 1.72916),  # 10
        (934.34, 0.126, None),
        (16.336, 1.43, 1.56732),
        (29.85, 1.504, None),
        (15.376, 1.529, 1.91082),
        (8.622, 0.01, 1.514),  # 15
        (8.622, 2.723, 1.497),
        (42.502, d17, None),
        (21.54, 3.766, 1.51633),
        (-27.238, d19, None),
        (-81.427, 0.7, 1.91082),  # 20
        (9.677, 2.994, 1.497),
        (49.69, 2.212, None),
        (74.692, 2.188, 1.68893),
        (-43.698, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019620B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
