"""Projection television lens with a thin correction lens, 6 lenses, f = 135.05 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d12
    1: (50.38, 11.31),
    2: (46.44, 4.99),
    3: (43.38, 0.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.388e-07, -2.185e-11, -9.592e-16, -3.269e-19, -1.475e-22, 2.055e-26),
    2: (0.0, 6.584e-09, -3.88e-12, -1.779e-15, -3.821e-19, -4.385e-23, 7.238e-27),
    9: (0.0, 3.096e-07, 1.208e-10, -9.276e-14, 3.919e-17, -1.022e-20, 3.23e-25),
    10: (0.0, 4.304e-07, -1.594e-11, 1.444e-13, -1.501e-16, 6.239e-20, -1.204e-23),
    11: (0.0, 1.151e-07, 6.788e-11, 4.601e-14, 7.941e-17, -4.504e-20, 8.758e-24),
    12: (0.0, 8.256e-08, -1.621e-10, 1.331e-13, -5.933e-17, 1.571e-20, -1.98e-24),
}  # fmt: skip


def rows(d2, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (178.554, 13.0, 1.491),  # 1
        (2078.521, d2, None),
        (-255.343, 5.89, 1.689),
        (123.551, 1.03, None),
        (131.041, 28.64, 1.589),  # 5
        (-177.989, 0.2, None),
        (109.648, 30.28, 1.517),
        (-205.352, 0.21, None),
        (100.488, 8.83, 1.491),
        (92.312, 70.634, None),  # 10
        (-50.216, 4.0, 1.491),
        (-368.024, d12, None),
        (INF, -1.751949, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-9")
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
