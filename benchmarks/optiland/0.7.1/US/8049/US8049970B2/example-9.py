"""Zoom lens, 8 elements, 6.62 to 31.64 mm, f/3.82 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (1.12, 12.66, 5.19, 3.03),
    2: (7.18, 6.25, 8.85, 3.59),
    3: (12.54, 1.55, 14.31, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000768359, -2.74885e-05, 5.0516e-07, -3.51817e-09),
    6: (-0.296, 0.000206227, 1.05145e-05, -3.20724e-06, 5.51277e-08),
    10: (-0.166, -0.000357087, 6.29255e-05, -2.028e-07, 1.01728e-06),
    11: (0.0, 0.0010771, 7.69622e-05, 3.07399e-06, 1.50112e-06),
    15: (-1.49, 5.63156e-05, 3.25061e-06, -1.24032e-07, 2.58656e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (18.613, 0.83, 2.0017),  # 1
        (14.132, 0.32, None),
        (15.458, 3.0, 1.72916),
        (-7762.115, d4, None),
        (-19.9, 1.0, 1.80495),  # 5
        (4.735, 1.32, None),
        (7.926, 2.25, 2.0017),
        (18.204, d8, None),
        (INF, 0.1, None),
        (5.243, 2.14, 1.58313),  # 10
        (-14.423, 0.1, None),
        (13.297, 1.41, 1.6968),
        (-13.297, 0.84, 1.68893),
        (4.302, d14, None),
        (12.62, 2.32, 1.52542),  # 15
        (-41.64, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.48, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8049970B2/example-9")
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
