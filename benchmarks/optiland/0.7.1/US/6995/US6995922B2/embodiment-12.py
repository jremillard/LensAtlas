"""Zoom lens, 9 elements, 3.5792 to 10.3082 mm, f/2.8661 to 4.7381. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (0.99493, 7.80489, 6.4882, 1.19512, 1.20075, 0.90002),
    2: (5.29555, 3.49887, 4.54211, 3.15204, 1.19911, 0.89493),
    3: (7.90023, 0.89972, 1.00154, 6.67792, 1.20428, 0.90026),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0006991, -5.32e-06, 5.1494e-08),
    3: (0.0, -0.00025089, 1.4153e-08, 2.0781e-08),
    5: (0.0, 0.0013578, 7.8893e-06, -6.6111e-08),
    6: (0.0, 0.00082151, 1.5236e-05, 1.6217e-06),
    10: (0.0, -0.00020678, -7.1539e-06, 9.3311e-07),
    11: (0.0, 0.00081607, -3.9364e-06, 1.4308e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-9.0619, 10.0, 1.68893),  # 1
        (INF, 0.15, None),
        (17.2821, 2.4, 1.8061),
        (-21.5319, d4, None),
        (-7.7097, 0.8, 1.7432),  # 5
        (14.4282, 0.6, None),
        (23.9607, 1.5, 1.84666),
        (-44.794, d8, None),
        (INF, d9, None),
        (6.1037, 2.8002, 1.6935),  # 10
        (-16.4369, 0.15, None),
        (10.2395, 1.9994, 1.6968),
        (-17.5185, 0.7, 1.84666),
        (3.8167, d14, None),
        (6.7418, 1.5, 1.6968),  # 15
        (11.9475, d16, None),
        (7.8831, 2.0, 1.58423),
        (INF, 0.7, None),
        (INF, 0.6, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-12")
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
