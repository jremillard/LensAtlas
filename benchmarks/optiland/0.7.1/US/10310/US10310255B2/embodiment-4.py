"""Zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.06 to 5.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.77  # no value depends on it

POSITIONS = {  # d3, d9, d17, d20, d22, d24
    1: (1.07, 26.32, 3.0, 5.29, 2.75, 7.28),
    2: (6.74, 8.38, 7.89, 2.8, 2.59, 16.79),
    3: (29.5, 0.3, 10.84, 4.19, 2.5, 24.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -3.11993e-06, -1.04135e-08, 3.77325e-10, 0.0),
    11: (0.0, 2.38275e-05, -6.90804e-09, 0.0, 0.0),
    16: (0.0, 3.00443e-05, 9.1974e-09, 1.16771e-08, 0.0),
    18: (0.0, -6.91808e-06, 3.15669e-07, -3.00652e-09, 0.0),
    24: (0.0, -5.8681e-06, 7.17359e-08, -2.50306e-10, -8.26182e-13),
}  # fmt: skip


def rows(d3, d9, d17, d20, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (60.712, 1.4, 1.92286),  # 1
        (45.17, 5.03, 1.7725),
        (722.3, d3, None),
        (5825.642, 1.1, 1.83481),
        (15.973, 7.67, None),  # 5
        (-34.362, 0.9, 1.72916),
        (1116.471, 0.1, None),
        (39.874, 2.18, 1.95906),
        (210.086, d9, None),
        (16.017, 4.34, 1.7433),  # 10
        (206.851, 0.47, None),
        (13.055, 3.4, 1.497),
        (35.589, 0.6, 1.84666),
        (10.762, 1.92, None),
        (28.934, 1.88, 1.55332),  # 15
        (-105.959, 1.4, None),
        (INF, d17, None),
        (65.875, 0.8, 1.85135),
        (17.641, 1.11, 1.80809),
        (27.098, d20, None),  # 20
        (28.494, 3.88, 1.6968),
        (-38.147, d22, None),
        (-27.169, 1.2, 1.85135),
        (-160.238, d24, None),
        (INF, 1.03, 1.51633),  # 25
        (INF, 1.49, None),
        (INF, 0.92, 1.51633),
        (INF, 0.5, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10310255B2/embodiment-4")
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
