"""Zoom lens, 6 elements, 75 to 107 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d10, d12, d14
    1: (3.3346, 12.2233, 0.1, 36.7192, -239.882788),
    2: (10.64884, 13.11322, 3.475127, 26.4693, -239.808949),
    3: (18.5032, 11.6902, 6.46482, 18.6893, -239.742702),
    4: (26.8121, 8.44373, 9.03665, 13.0886, -239.680218),
    5: (36.1109, 3.07643, 10.9228, 10.0, -239.621042),
}

ASPHERES = {  # surface: K, A4
    12: (-3.534751, -3.23263e-07),
}  # fmt: skip


def rows(d4, d6, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (111.5325793, 3.741963833, 1.6297),  # 1
        (-102.6903231, 0.1, None),
        (29.90536906, 8.889701454, 1.587387),
        (25.34858207, d4, None),
        (248.6520381, 3.0, 1.614453),  # 5
        (-126.4800272, d6, None),
        (-24.61105688, 7.570898884, 1.747787),
        (151.2002378, 4.937420668, None),
        (338.0288296, 10.95265452, 1.493233),
        (-29.36925004, d10, None),  # 10
        (350.6016197, 5.460926246, 1.619161),
        (-83.06598823, d12, None),
        (INF, 240.0, None),
        (-240.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7295378B2/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
