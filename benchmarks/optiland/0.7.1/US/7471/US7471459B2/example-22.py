"""Zoom lens, 6 elements, 5.96 to 17.14 mm, f/3.41 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.66, 2.66, 6.26),
    2: (4.78, 3.12, 9.13),
    3: (0.95, 3.06, 14.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.273, -4.57253e-05, -8.76429e-06, 2.14403e-08, -2.20356e-08),
    6: (-0.978, 0.00262235, 5.71552e-05, 1.38662e-05, -7.2572e-08),
    9: (0.0, 0.00742985, 0.0006754, 0.000192625, 1.93182e-05),
    10: (0.0, 0.000504258, 0.00020983, 1.45376e-05, 2.75747e-06),
    11: (0.0, 0.000421538, 0.000153746, 4.60241e-06, 4.3543e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (157.02, 1.0, 1.8061),  # 1
        (4.547, 1.05, None),
        (6.272, 2.2, 1.8081),
        (13.255, d4, None),
        (INF, -0.45, None),  # 5
        (3.721, 1.4, 1.7432),
        (-7358.609, 0.5, 1.68893),
        (3.002, 1.19, 1.51633),
        (6.657, d9, None),
        (11.922, 1.1, 1.52511),  # 10
        (30423.657, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-22")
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
