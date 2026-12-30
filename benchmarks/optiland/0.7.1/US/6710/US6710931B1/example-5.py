"""Zoom projection lens, 10 elements, 28.9 to 86.89 mm, f/4 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19
    1: (38.01, 1.55, 12.71, 38.655237),
    2: (13.73, 7.2, 7.06, 13.3),
    3: (1.09, 13.24, 1.02, 36.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.14995e-05, -1.88071e-08, 6.82596e-10, -4.81611e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (35.198, 1.8, 1.72342),  # 1
        (18.688, 9.91, None),
        (-75.702, 1.6, 1.622992),
        (42.141, 0.9, None),
        (31.598, 2.97, 1.84666),  # 5
        (71.86, d6, None),
        (43.415, 2.3, 1.658441),
        (-241.234, 0.1, None),
        (27.19, 1.0, 1.84666),
        (15.034, 5.65, 1.570989),  # 10
        (-97.682, d11, None),
        (INF, 1.77, None),
        (-74.227, 0.8, 1.688931),
        (14.23, 2.47, 1.805181),
        (58.52, d15, None),  # 15
        (3775.366, 1.0, 1.58306),
        (54.758, 1.13, None),
        (-120.938, 2.3, 1.51633),
        (-26.355, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710931B1/example-5")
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
