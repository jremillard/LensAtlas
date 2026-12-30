"""Zoom lens, 8 elements, 5.53 to 15.81 mm, f/2.88 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14, d16
    1: (14.17, 2.93, 2.07, 0.62, 1.641474),
    2: (5.55, 3.88, 6.17, 0.62, 1.621521),
    3: (1.61, 2.67, 12.41, 0.62, 1.607751),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.41583, 0.000976072, -9.03089e-08, -6.9895e-08, -6.63746e-10),
    6: (0.0, -0.000338751, -6.68862e-06, -9.09232e-07, 5.06617e-08),
    10: (0.0, 0.00114242, 8.25156e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (387.456, 1.3, 1.80238),  # 1
        (4.546, 1.34, None),
        (7.799, 2.0, 1.84666),
        (30.0, d4, None),
        (INF, 0.7, None),  # 5
        (6.131, 1.7, 1.74013),
        (-41.065, 0.54, None),
        (13.978, 2.04, 1.804),
        (-7.162, 0.7, 1.83243),
        (4.823, d10, None),  # 10
        (25.496, 1.2, 1.772499),
        (9164.339, d12, None),
        (26.209, 1.2, 1.805181),
        (-41.698, d14, None),
        (INF, 2.3, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924939B2/example-3")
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
