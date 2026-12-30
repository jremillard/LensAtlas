"""Zoom lens, 8 elements, 5.99 to 21.22 mm, f/2.88 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (25.64, 4.16, 4.76, 1.415889),
    2: (6.58, 3.25, 15.23, 1.40939),
    3: (2.27, 3.85, 23.47, 1.405049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.689619, -2.19308e-05, -2.01588e-06, 1.78555e-08, -1.62046e-10),
    10: (-0.867316, -8.58964e-05, -3.49228e-06, 9.91722e-10, -2.01219e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (31.993, 1.7, 1.80238),  # 1
        (9.752, 1.67, None),
        (30.104, 1.0, 1.834807),
        (8.61, 2.86, None),
        (13.573, 2.7, 1.84666),  # 5
        (44.148, d6, None),
        (INF, 0.8, None),
        (9.167, 2.3, 1.583126),
        (-185.071, 1.15, None),
        (10.575, 3.18, 1.72727),  # 10
        (-11.707, 0.7, 1.72825),
        (5.908, d12, None),
        (21.517, 2.62, 1.496999),
        (-58.326, d14, None),
        (18.929, 1.65, 1.48749),  # 15
        (-1220.307, 1.0, None),
        (INF, 2.4, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989943B2/example-3")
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
