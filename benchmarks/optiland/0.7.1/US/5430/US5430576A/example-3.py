"""Zoom lens, 7 elements, 1 to 5.61 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.26, 2.24, 0.79, 0.9967583),
    2: (1.53, 0.96, 0.38, 1.405899),
    3: (2.29, 0.21, 0.8, 0.9774793),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0110972, 0.00180918, -0.0015607),
    4: (0.0, 0.00944629, 0.00215273, -0.00118989),
    5: (0.0, -0.0041394, 0.337476, -0.378685),
    6: (0.0, -0.522098, 0.45633, -1.8005),
    10: (0.0, -0.061807, 0.0222474, -0.0295458),
    15: (0.0, 0.0091957, 0.0239737, -0.076245),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (11.4486, 0.1492, 1.80518),  # 1
        (3.6375, 0.1089, None),
        (2.0518, 0.6715, 1.60311),
        (-5.2749, d4, None),
        (-2.1595, 0.0895, 1.7725),  # 5
        (0.7046, 0.2761, None),
        (1.6471, 0.2537, 1.84666),
        (5.9875, d8, None),
        (INF, 0.18, None),
        (1.5668, 0.4029, 1.51633),  # 10
        (-22.025, d11, None),
        (2.8928, 0.0895, 1.84666),
        (1.2741, 0.0179, None),
        (1.4631, 0.5372, 1.60311),
        (-2.3704, 0.5969, None),  # 15
        (INF, 0.8357, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5430576A/example-3")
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
