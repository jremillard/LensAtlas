"""Zoom lens, 11 elements, 5.2 to 29.98 mm, f/2.8 to 4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21
    1: (1.0, 21.01, 5.0, 17.972709),
    2: (17.43, 6.58, 3.0, 23.765516),
    3: (25.02, 1.0, 1.0, 31.269062),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -4.72715e-20, 2.08654e-06, -5.32415e-08, 1.13164e-09),
    18: (0.0, 0.000107593, 1.56693e-06, -2.26281e-08, 5.89758e-10),
}  # fmt: skip


def rows(d5, d13, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (337.57, 2.93, 1.80518),  # 1
        (42.309, 9.5, 1.60311),
        (-226.93, 0.1, None),
        (37.886, 5.0, 1.834),
        (120.528, d5, None),  # 5
        (35.26, 1.5, 1.7725),
        (9.8, 6.18, None),
        (-32.518, 1.01, 1.816),
        (16.139, 0.3, None),
        (14.0, 4.5, 1.84666),  # 10
        (-25.0, 0.8, None),
        (-17.059, 1.5, 1.7725),
        (75.779, d13, None),
        (INF, 2.0, None),
        (-9.412, 1.0, 1.84666),  # 15
        (-13.64, d16, None),
        (25.424, 4.19, 1.52542),
        (-16.36, 7.09, None),
        (37.426, 1.0, 1.84666),
        (13.72, 5.0, 1.60311),  # 20
        (-20.381, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229962B1/embodiment-5")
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
