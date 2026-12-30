"""Zoom lens, 8 elements, 2.49 to 5.68 mm, f/0.95 to 1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.12  # no value depends on it

POSITIONS = {  # d7, d8, d15, d17
    1: (9.93, 5.48, 2.0, 1.316386),
    2: (2.1, 0.88, 6.6, 1.319477),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-1.3119479, -0.001218642, 0.0007246816, -0.0006302984, 7.570227e-05, 1.189115e-05, -3.57437e-06, -2.590567e-07, 5.2842e-08),
    15: (-3.2183366, -0.001553495, 0.001292285, -0.0005186717, 3.768057e-05, 3.353471e-06, 1.270727e-07, -1.234525e-07, -1.419697e-08),
}  # fmt: skip


def rows(d7, d8, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (35.912, 0.75, 1.6968),  # 1
        (7.724, 0.5, None),
        (9.596, 0.8, 1.69895),
        (5.536, 3.557, None),
        (-10.5, 0.64, 1.497),  # 5
        (9.821, 2.58, 1.84666),
        (64.005, d7, None),
        (INF, d8, None),
        (10.978, 2.899, 1.72916),
        (74.972, 0.485, None),  # 10
        (8.228, 4.609, 1.497),
        (-17.962, 0.65, 1.84666),
        (9.189, 0.258, None),
        (7.274, 4.356, 1.6935),
        (-11.868, d15, None),  # 15
        (INF, 3.32, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046454B2/embodiment-1")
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
print(json.dumps(out))
