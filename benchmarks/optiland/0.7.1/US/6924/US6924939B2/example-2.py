"""Zoom lens, 8 elements, 5.32 to 15.2 mm, f/2.88 to 5.07. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d14, d16
    1: (14.32, 2.92, 1.87, 0.62, 1.641566),
    2: (5.61, 3.85, 5.89, 0.62, 1.638776),
    3: (1.62, 2.67, 12.01, 0.62, 1.640104),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8156, 0.00017162, 6.78621e-07, 2.35866e-08, -3.13292e-09),
    6: (0.0, -0.000307465, -1.1317e-05, -7.97563e-09, -7.86397e-09),
    10: (0.0, 0.00126242, 0.000100141, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (263.503, 1.3, 1.80238),  # 1
        (4.549, 1.48, None),
        (8.071, 2.0, 1.84666),
        (30.0, d4, None),
        (INF, 0.7, None),  # 5
        (6.017, 1.7, 1.74013),
        (-58.8, 0.6, None),
        (12.727, 1.9, 1.804),
        (-12.172, 0.7, 1.83243),
        (4.715, d10, None),  # 10
        (16.537, 1.2, 1.51633),
        (6125.345, d12, None),
        (24.797, 1.2, 1.761821),
        (-38.094, d14, None),
        (INF, 2.3, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924939B2/example-2")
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
