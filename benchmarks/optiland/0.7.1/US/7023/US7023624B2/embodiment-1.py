"""Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d25
    1: (0.14, 3.39, 0.99, 0.433705),
    2: (2.64, 0.89, 0.4, 1.019397),
    3: (3.34, 0.19, 1.13, 0.306907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.692971, -0.000571811, 0.00213071, -0.00202829, 0.0010935),
    18: (-3.65825, 0.00247064, 0.0154845, -0.0249725, 0.0128664),
}  # fmt: skip


def rows(d5, d12, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (10.106, 0.24, 1.84666),  # 1
        (4.553, 1.15, 1.603112),
        (-37.625, 0.04, None),
        (4.041, 0.68, 1.772499),
        (11.869, d5, None),  # 5
        (11.248, 0.14, 1.834807),
        (1.174, 0.55, None),
        (-3.018, 0.12, 1.804),
        (5.244, 0.18, None),
        (3.052, 0.48, 1.84666),  # 10
        (-3.775, 0.12, 1.834807),
        (17.868, d12, None),
        (1.668, 0.48, 1.6935),
        (16.532, 0.24, None),
        (INF, 0.13, None),  # 15
        (2.764, 0.14, 1.84666),
        (1.391, 0.48, None),
        (3.46, 0.36, 1.48749),
        (-15.631, 0.24, None),
        (INF, d20, None),  # 20
        (2.577, 0.77, 1.696797),
        (-1.908, 0.12, 1.84666),
        (-6.47, 0.8, None),
        (INF, 0.54, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7023624B2/embodiment-1")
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
