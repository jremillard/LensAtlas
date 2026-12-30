"""Zoom lens, 5 elements, 23.2 to 87.8 mm, f/5.65 to 10.75. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d11
    1: (1.3, 6.61, 9.008397),
    2: (5.51, 3.28, 24.236117),
    3: (7.97, 1.08, 56.414144),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.000307526, 2.67429e-06, -4.51586e-07, 1.26442e-08, -3.08881e-10),
    9: (0.0, 0.000311796, 2.94967e-06, -4.5511e-07, 1.87649e-08, -3.67084e-10),
    10: (0.407, -6.48991e-05, -2.52187e-06, 3.72485e-07, -1.06582e-08, 1.0933e-10),
    11: (0.0, -0.000504042, 7.53848e-06, -7.65779e-08, 3.46654e-10, -1.8958e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-14.44, 0.8, 1.739071),  # 1
        (-35.294, 0.1, None),
        (15.442, 1.68, 1.48749),
        (-20.778, d4, None),
        (INF, 1.39, None),  # 5
        (-7.074, 0.8, 1.500265),
        (-10.818, 1.9, None),
        (52.773, 3.5, 1.48749),
        (-7.134, d9, None),
        (-10.116, 1.0, 1.527381),  # 10
        (17.197, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-1")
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
