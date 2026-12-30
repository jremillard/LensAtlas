"""Zoom lens, 12 elements, 8.6 to 15.01 mm, f/4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.43  # no value depends on it

POSITIONS = {  # d9, d23
    1: (13.27, 39.991409),
    2: (6.73, 47.1811),
    3: (2.01, 56.236224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -1.80715e-05, -1.97404e-08, -4.11291e-11, -2.64822e-13),
}  # fmt: skip


def rows(d9, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (62.0, 2.6, 1.804),  # 1
        (18.1, 15.87, None),
        (44.27, 1.8, 1.804),
        (15.51, 5.29, None),
        (-37.971, 1.26, 1.497),  # 5
        (13.995, 7.0, 1.8061),
        (-39.484, 1.63, None),
        (-21.577, 1.3, 1.883),
        (-953.223, d9, None),
        (INF, 0.3, None),  # 10
        (21.1, 2.0, 1.6727),
        (-139.71, 0.99, None),
        (INF, 1.99, None),
        (-32.692, 0.84, 1.883),
        (13.413, 3.31, 1.5927),  # 15
        (-68.214, 0.28, None),
        (34.223, 4.6, 1.48749),
        (-10.556, 1.12, 1.8061),
        (-104.234, 0.22, None),
        (103.46, 4.97, 1.497),  # 20
        (-15.066, 0.33, None),
        (123.95, 2.43, 1.58313),
        (-42.35, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223439B2/example-5")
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
