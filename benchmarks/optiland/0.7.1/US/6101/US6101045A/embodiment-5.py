"""Zoom lens, 5 elements, 36 to 68.6 mm, f/3.57 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (12.089, 7.358341),
    2: (7.028, 19.98342),
    3: (3.5, 36.75436),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-0.0047, 0.0, -0.00024279759, 0.0, -4.2126858e-07, 0.0, 2.5437191e-09, 0.0, -2.8686297e-10, 0.0, 4.2969158e-12, 0.0, 0.0),
    2: (0.0, 0.0, -0.00021274712, 0.0, 1.3146605e-06, 0.0, -5.6256766e-08, 0.0, 1.2424906e-09, 0.0, -8.941574e-12, 0.0, 0.0),
    6: (0.0, 0.0, 0.0, 0.0, 6.5996618e-07, 0.0, -3.6475126e-08, 0.0, 6.887753e-10, 0.0, 0.0, 0.0, -1.0873675e-13),
    8: (0.0, 5.4419114e-05, 4.8059016e-05, 3.0448522e-06, -1.9922398e-07, -3.6342435e-08, 2.8682819e-08, -1.9327248e-09, -7.7665404e-11, -1.2610123e-12, 1.060966e-12, 0.0, -4.2068622e-17),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (42.117, 2.485, 1.84506),  # 1
        (24.487, 3.803, None),
        (-370.113, 3.854, 1.5168),
        (-13.069, 1.261, None),
        (INF, 1.261, None),  # 5
        (32.401, 2.028, 1.5168),
        (85.0, d7, None),
        (-33.106, 3.397, 1.5251),
        (-22.27, 5.042, None),
        (-10.324, 1.261, 1.713),  # 10
        (-39.54, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101045A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
