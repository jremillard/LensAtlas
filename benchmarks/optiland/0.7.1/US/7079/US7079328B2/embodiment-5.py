"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d13
    1: (12.7002, 3.0, 3.0968),
    2: (7.1366, 4.0616, 7.5989),
    3: (2.0, 7.6089, 9.1882),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0004139, -1.7765e-06, 2.2553e-08),
    7: (0.0, -0.00021132, -4.9603e-06, -5.6814e-08),
    11: (0.0, 0.00076745, 3.0761e-06, 9.3343e-07),
    15: (0.0, 0.0010585, -1.481e-05, 1.4562e-07),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-15.01, 8.3, 1.5091),  # 1
        (INF, 0.9, None),
        (-6.59, 1.1, 1.744),
        (6.89, 2.89, 1.6989),
        (-16.61, d5, None),  # 5
        (INF, 0.0, None),
        (6.8, 4.36, 1.4875),
        (-14.79, 0.1, None),
        (8.99, 1.96, 1.4875),
        (-13.39, 1.1, 1.7552),  # 10
        (24.94, d11, None),
        (-30.73, 1.3, 1.5174),
        (5.55, d13, None),
        (20.18, 2.3, 1.575),
        (-7.62, 0.11, None),  # 15
        (INF, 1.2, 1.5163),
        (INF, 1.34, 1.5477),
        (INF, 0.3, None),
        (INF, 0.75, 1.5163),
        (INF, 1.19, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079328B2/embodiment-5")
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
