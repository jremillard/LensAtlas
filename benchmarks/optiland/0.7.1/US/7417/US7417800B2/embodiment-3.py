"""Zoom lens, 9 elements, 6.28 to 16.60 mm, f/2.9 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.31  # no value depends on it

POSITIONS = {  # d7, d14, d16, d18, d22
    1: (12.66, 3.5, 1.62, 3.28, 0.590281),
    2: (7.58, 8.27, 4.41, 0.8, 0.589157),
    3: (0.5, 6.87, 11.45, 2.24, 0.586159),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00016899, -4.1581e-06, 5.5935e-09),
    9: (0.0, -0.00015155, -1.2743e-06, 0.0),
    10: (0.0, 0.00014142, 0.0, 0.0),
    17: (0.0, -0.0008957, 0.0, 0.0),
    18: (0.0, 1.6883e-05, 4.6079e-06, -4.242e-08),
}  # fmt: skip


def rows(d7, d14, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.8, 1.80442),  # 1
        (7.578, 2.02, None),
        (INF, 6.8, 1.834),
        (INF, 0.2, None),
        (19.353, 0.7, 1.6),  # 5
        (10.896, 1.36, 1.85),
        (23.482, d7, None),
        (INF, 0.5, None),
        (8.009, 2.0, 1.60093),
        (-29.525, 1.18, None),  # 10
        (5.749, 1.58, 1.48755),
        (14.647, 0.6, 1.80599),
        (3.318, 1.2, 1.53964),
        (4.985, d14, None),
        (11.279, 1.3, 1.61999),  # 15
        (24.161, d16, None),
        (-10.317, 1.8, 1.63515),
        (-6.726, d18, None),
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),  # 20
        (INF, 0.3, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7417800B2/embodiment-3")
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
