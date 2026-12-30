"""Zoom lens, 11 elements, 2.6 to 15.61 mm, f/1.5 to 3.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.13  # no value depends on it

POSITIONS = {  # d2, d10, d20, d22, d24
    1: (0.65, 35.86, 1.43, 5.09, 1.00676),
    2: (20.37, 7.37, 11.38, 3.91, 1.00045),
    3: (17.33, 1.64, 20.77, 3.29, 0.99734),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.000101039, -1.29808e-06, 1.31431e-08, -1.96751e-10),
    13: (0.0, 0.000134282, -1.37313e-06, 3.87105e-08, -3.39226e-10),
    21: (0.0, -0.000418242, 2.39785e-05, -1.25243e-06, 4.46407e-08),
    22: (0.0, -5.28389e-05, 1.91627e-05, -9.14203e-07, 2.61457e-08),
}  # fmt: skip


def rows(d2, d10, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (37.228, 3.9, 1.6968),  # 1
        (53.229, d2, None),
        (27.502, 0.8, 2.001),
        (10.716, 5.8, None),
        (52.184, 0.7, 1.883),  # 5
        (11.629, 4.88, None),
        (-23.408, 0.7, 1.59522),
        (31.045, 0.56, None),
        (26.34, 3.8, 2.103),
        (-490.072, d10, None),  # 10
        (INF, 0.31, None),
        (9.069, 4.43, 1.4971),
        (-32.38, 1.0, None),
        (10.055, 1.0, 1.90366),
        (6.505, 1.09, None),  # 15
        (7.156, 1.51, 1.90043),
        (11.844, 0.73, None),
        (20.71, 0.5, 2.001),
        (6.095, 2.72, 1.497),
        (-19.85, d20, None),  # 20
        (-9.39, 2.27, 1.88202),
        (-7.996, d22, None),
        (INF, 1.0, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9696525B2/table-1")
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
