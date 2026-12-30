"""Zoom lens, 9 elements, 1 to 9.5 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d20
    1: (0.15, 2.97, 1.33, 1.57, 0.2188242),
    2: (1.86, 1.26, 0.62, 2.29, 0.21317),
    3: (2.86, 0.26, 1.33, 1.57, 0.2205865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.9248, -0.031661, -0.0073074, -0.0065265, 0.0025889),
    18: (-0.17452, -0.0052192, -0.014009, -0.0094874, -0.0016398),
}  # fmt: skip


def rows(d5, d11, d14, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.3721, 0.2037, 1.80518),  # 1
        (3.6898, 1.0741, 1.60311),
        (-102.0935, 0.037, None),
        (3.2827, 0.5926, 1.6968),
        (9.1512, d5, None),  # 5
        (5.8526, 0.0926, 1.7725),
        (1.0841, 0.5241, None),
        (-2.0633, 0.0926, 1.6968),
        (1.7306, 0.2037, None),
        (2.2528, 0.2963, 1.84666),  # 10
        (17.305, d11, None),
        (INF, 0.2037, None),
        (2.8223, 0.537, 1.58313),
        (-6.0918, d14, None),
        (2.7375, 0.0926, 1.84666),  # 15
        (1.2898, 0.059, None),
        (1.4738, 0.7222, 1.58313),
        (-2.9458, d18, None),
        (INF, 0.9815, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-14")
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
