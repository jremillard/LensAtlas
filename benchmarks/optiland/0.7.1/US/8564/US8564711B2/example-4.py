"""Zoom lens, 11 elements, 4.67 to 107.28 mm, f/3.45 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19, d21
    1: (0.3, 23.5, 2.15, 2.62, 6.84),
    2: (6.37, 13.06, 4.12, 4.73, 6.94),
    3: (16.38, 8.38, 6.45, 7.28, 4.89),
    4: (21.82, 3.41, 9.72, 11.8, 5.38),
    5: (30.94, 1.2, 6.43, 13.83, 4.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.29e-06, -1.03e-07, -1.45e-07, 0.0),
    9: (0.0, 1.47e-05, 1.08e-06, -5.23e-08, 0.0),
    13: (0.0, -0.000192, 5.35e-07, 7.65e-07, 0.0),
    14: (0.0, 0.000466, 1.11e-05, 4.23e-07, 6.66e-08),
    17: (0.0, -1.64e-05, -1.51e-07, -6.78e-07, 0.0),
    18: (0.0, 4.57e-06, -1.54e-05, 1.19e-06, 0.0),
    19: (0.0, -2.52e-05, -7.3e-06, -3.07e-07, 0.0),
    20: (0.0, 0.000102, 1.06e-05, -2.73e-11, 5.92e-11),
    21: (0.0, -6.63e-06, 1.18e-05, 2.57e-12, -2.3e-12),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (38.71, 0.9, 2.00069),  # 1
        (28.412, 3.0, 1.497),
        (-1812.198, 0.1, None),
        (27.281, 1.8, 1.59282),
        (68.974, d5, None),  # 5
        (31.9, 0.4, 1.883),
        (6.138, 3.83, None),
        (-11.729, 0.3, 1.7432),
        (31.039, 0.3, None),
        (16.533, 1.43, 1.94595),  # 10
        (INF, d11, None),
        (INF, 0.0, None),
        (6.078, 2.62, 1.58913),
        (277.137, 0.64, None),
        (14.569, 0.4, 1.91082),  # 15
        (4.451, 2.4, 1.51633),
        (-13.486, d17, None),
        (-50.602, 0.6, 1.5254),
        (7.176, d19, None),
        (18.439, 2.1, 1.497),  # 20
        (-22.666, d21, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8564711B2/example-4")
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
