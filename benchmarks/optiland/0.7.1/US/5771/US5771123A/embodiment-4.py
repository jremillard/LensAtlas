"""Zoom lens, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d19, d24
    1: (0.19, 4.08, 1.88, 1.26596),
    2: (3.2, 1.06, 0.94, 2.20353),
    3: (4.05, 0.21, 1.88, 1.266265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.38534, 0.00060494, 0.000623574, -0.000745221, 0.000368847),
    22: (5.05725, 0.00786776, 0.00173954, -0.00176403, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (8.662, 0.25, 1.84666),  # 1
        (4.631, 1.0, 1.603112),
        (-438.91, 0.04, None),
        (4.598, 0.64, 1.712995),
        (14.935, d5, None),  # 5
        (12.015, 0.13, 1.772499),
        (1.196, 0.53, None),
        (-2.657, 0.11, 1.696797),
        (2.778, 0.18, None),
        (2.742, 0.3, 1.84666),  # 10
        (25.258, d11, None),
        (INF, 0.21, None),
        (4.246, 0.8, 1.583126),
        (-2.073, 0.13, 1.834),
        (-3.846, 0.14, None),  # 15
        (INF, 0.18, 1.523),
        (INF, 0.66, 1.4165),
        (INF, 0.18, 1.523),
        (INF, d19, None),
        (2.538, 0.13, 1.805181),  # 20
        (1.433, 0.77, 1.583126),
        (-6.148, 0.54, None),
        (INF, 0.8, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771123A/embodiment-4")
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
