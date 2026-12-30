"""Zoom lens, 7 elements, 8 to 22.01 mm, f/2.89 to 5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (17.03, 8.56, 1.017656),
    2: (2.6, 23.0, 1.034988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.00679, 0.000117107, -4.75153e-06, 8.18901e-08, -5.81788e-10),
    2: (-2.9716, 0.00122469, -2.34701e-05, 3.87317e-07, -3.25219e-09),
    6: (0.28504, -6.39013e-05, -1.47297e-06, -5.95988e-08, -6.68611e-09),
    7: (0.06223, 0.000262958, -3.42243e-06, -3.38805e-07, -2.88129e-10),
    11: (-7.84343, 0.00168951, -8.33833e-05, -2.64899e-06, -1.0694e-08),
    12: (3.45181, 0.00276552, -3.84376e-05, -1.51248e-06, -4.20761e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (79.214, 1.2, 1.8061),  # 1
        (6.467, 3.59, None),
        (12.634, 1.91, 1.92285),
        (24.05, d4, None),
        (INF, 0.4, None),  # 5
        (6.617, 2.28, 1.6935),
        (41.418, 0.65, None),
        (36.304, 1.78, 1.713),
        (-14.0, 0.55, 1.84665),
        (49.614, 0.53, None),  # 10
        (857.306, 1.0, 1.72249),
        (25.755, d12, None),
        (91.393, 1.92, 1.48749),
        (-26.397, 3.53, None),
        (INF, 1.08, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6919994B2/embodiment-1")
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
print(json.dumps(out))
