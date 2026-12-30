"""Zoom projection lens, 15 elements, 21.8 to 31.96 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11, d17, d20, d25, d31
    1: (3.4, 31.8, 25.45, 1.86, 2.0, 0.7, 4.902873),
    2: (3.4, 19.21, 22.88, 8.26, 2.11, 9.34, 4.901032),
    3: (3.4, 7.38, 14.42, 21.71, 2.49, 15.8, 4.92342),
    4: (4.19, 31.01, 25.45, 1.86, 2.0, 0.7, 4.905295),
    5: (2.57, 32.63, 25.45, 1.86, 2.0, 0.7, 4.901503),
    6: (4.19, 6.58, 14.42, 21.71, 2.49, 15.8, 4.933626),
    7: (2.57, 8.2, 14.42, 21.71, 2.49, 15.8, 4.925496),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.994e-05, -8.53e-08, 2.529e-10, -3.394e-13, 1.099e-16),
    4: (0.0, 2.05e-05, -9.984e-08, 1.809e-10, -1.919e-14, -8.454e-16),
}  # fmt: skip


def rows(d7, d9, d11, d17, d20, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (40.155, 2.0, 1.805),  # 1
        (20.604, 6.48, None),
        (70.343, 3.2, 1.529),
        (27.417, 12.04, None),
        (-24.965, 1.7, 1.487),  # 5
        (201.643, 5.61, 1.8),
        (-49.877, d7, None),
        (-51.434, 3.04, 1.834),
        (-42.602, d9, None),
        (52.101, 5.09, 1.834),  # 10
        (-817.882, d11, None),
        (99.407, 4.87, 1.487),
        (-29.364, 1.2, 1.806),
        (-645.94, 2.02, None),
        (-50.174, 2.7, 1.805),  # 15
        (-34.227, 0.5, None),
        (INF, d17, None),
        (-74.947, 1.2, 1.8),
        (22.829, 7.18, 1.589),
        (-35.999, d20, None),  # 20
        (-22.268, 1.3, 1.8),
        (72.709, 6.44, 1.487),
        (-35.549, 0.64, None),
        (151.375, 8.75, 1.496),
        (-30.807, d25, None),  # 25
        (82.937, 3.85, 1.805),
        (-299.797, 1.3, None),
        (INF, 34.6, 1.516),
        (INF, 4.0, None),
        (INF, 21.0, 1.805),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817345B2/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
