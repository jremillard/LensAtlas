"""Zoom lens, 4 elements, 5.41072 to 16.01169 mm, f/2.8455 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9
    1: (19.41025, 6.59089),
    2: (10.42151, 8.30259),
    3: (0.80861, 13.6945),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00046231, -9.309e-06, 5.9496e-08),
    2: (0.0, 0.00022771, -2.1739e-06, -3.959e-07),
    3: (0.0, -0.00071846, -1.2111e-05, -2.4843e-07),
    4: (0.0, -0.00071646, -1.4283e-05, -4.2107e-08),
    6: (0.0, -0.00067488, -1.4547e-05, -8.4502e-06),
    7: (0.0, -0.0012345, -2.0213e-05, -4.5953e-09),
    9: (0.0, 0.0036259, 0.00023086, 2.6515e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (76.7196, 1.2, 1.788),  # 1
        (6.6378, 3.0972, None),
        (10.9897, 1.2062, 1.84666),
        (18.4564, d4, None),
        (INF, 0.8, None),  # 5
        (5.1898, 3.8593, 1.6935),
        (-9.7019, 0.0, None),
        (-104700.0, 0.8, 1.80518),
        (5.8643, d9, None),
        (INF, 1.44, 1.54771),  # 10
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212242B2/example-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
