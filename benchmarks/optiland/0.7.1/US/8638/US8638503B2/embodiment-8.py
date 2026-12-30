"""Zoom lens, 11 elements, 16.146 to 53.86 mm, f/3.64 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9, d11, d17, d21, d25
    1: (0.50072, 3.48321, 17.98655, 5.94076, 26.7382, 0.499982),
    2: (10.08202, 3.16098, 7.89556, 2.88738, 39.32604, 0.499975),
    3: (26.42607, 4.17288, 2.50075, 1.65198, 51.63369, 0.499861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.85564e-05, -1.21095e-06, 1.11349e-08, -5.45944e-11),
    7: (0.0, 1.9698e-06, -1.11409e-06, 8.66619e-09, -3.95187e-11),
    13: (0.0, -4.43923e-06, -9.17767e-08, 4.02177e-09, -1.68198e-10),
    14: (0.0, 2.83464e-05, -2.28005e-07, 6.99371e-09, -2.00528e-10),
    18: (-0.455153, -2.95253e-05, 2.34405e-08, -4.17936e-09, 2.54752e-12),
    19: (-0.6679, 2.33181e-05, 4.12081e-08, -4.20511e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d17, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (51.57017, 1.35033, 1.84666),  # 1
        (35.08789, 5.69112, 1.7725),
        (182.91872, d3, None),
        (44.57654, 0.98972, 2.001),
        (10.55643, 6.75921, None),  # 5
        (-44.69477, 0.80002, 1.7432),
        (47.5051, 1.35366, None),
        (32.75877, 3.82977, 1.84666),
        (-32.75877, d9, None),
        (-24.76086, 0.8, 1.6516),  # 10
        (-153.4119, d11, None),
        (INF, 1.40078, None),
        (18.96748, 3.75245, 1.51633),
        (-24.25341, 0.09999, None),
        (18.77954, 4.04255, 1.51742),  # 15
        (-18.77954, 1.3999, 1.834),
        (18.77954, d17, None),
        (22.71409, 5.00033, 1.58913),
        (-20.0266, 0.10002, None),
        (56.47649, 0.79994, 1.90366),  # 20
        (17.45296, d21, None),
        (INF, 0.7, 1.5377),
        (INF, 1.5, None),
        (INF, 0.7, 1.5),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8638503B2/embodiment-8")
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
