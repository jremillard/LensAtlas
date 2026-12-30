"""Zoom lens, 5 elements, 39.18 to 102 mm, f/4 to 8.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d9
    1: (4.02, 18.98, 9.686264),
    2: (12.21, 10.78, 32.293457),
    3: (15.92, 7.06, 54.736755),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.70412e-06, -1.97002e-08, 9.09167e-11),
    5: (0.0, -0.000151371, -3.76409e-07, -3.27915e-08),
    7: (0.0, -3.63448e-05, -3.00621e-07, -7.83003e-12),
    9: (0.0, -3.36075e-05, 6.663e-08, -2.98331e-10),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-164.79, 1.5, 1.58547),  # 1
        (127.435, 2.02, None),
        (16.572, 3.82, 1.48749),
        (65.131, d4, None),
        (-23.371, 1.5, 1.80518),  # 5
        (-39.403, 5.5, 1.62374),
        (-12.264, d7, None),
        (-14.566, 1.5, 1.72916),
        (-76.186, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-7")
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
