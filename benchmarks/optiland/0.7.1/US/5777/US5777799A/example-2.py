"""Zoom lens, 10 elements, 39 to 145 mm, f/3.8 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d18
    1: (4.02, 17.32, 9.482624),
    2: (17.89, 8.42, 30.190708),
    3: (25.52, 1.9, 74.578477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.1756, 4.4488e-05, 1.5494e-08, 8.7485e-11, 1.7197e-11),
    15: (0.574, 1.1289e-05, -1.3526e-07, 1.2966e-09, 0.0),
    17: (-0.8667, -3.2728e-06, 2.1171e-07, -2.0749e-09, 0.0),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-67.092, 1.2, 1.834),  # 1
        (25.741, 3.3, 1.54814),
        (-63.08, 0.2, None),
        (25.642, 3.8, 1.51742),
        (-92.552, d5, None),  # 5
        (INF, 1.5, None),
        (-16.418, 1.2, 1.7725),
        (18.249, 4.0, 1.72825),
        (-23.817, 0.2, None),
        (71.095, 3.73, 1.56384),  # 10
        (-16.579, 0.99, None),
        (-14.267, 1.2, 1.80518),
        (73.82, 4.09, 1.6968),
        (-14.288, d14, None),
        (-65.77, 3.85, 1.80518),  # 15
        (-24.688, 2.88, None),
        (-13.055, 1.85, 1.72916),
        (97.231, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777799A/example-2")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
