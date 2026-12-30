"""Zoom projection lens, 10 elements, 28.9 to 86.89 mm, f/3.83 to 5.88. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d15, d19, d20
    1: (34.38, 2.0, 14.09, 0.0, 38.719113),
    2: (12.71, 6.87, 9.21, 13.06, 38.734645),
    3: (1.09, 12.46, 3.62, 36.8, 38.737349),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.91256e-05, 4.84357e-08, -2.85693e-10, 1.98932e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (37.748, 1.8, 1.622992),  # 1
        (18.35, 9.59, None),
        (-90.75, 1.6, 1.622992),
        (43.103, 0.15, None),
        (28.478, 2.62, 1.84666),  # 5
        (48.635, d6, None),
        (50.008, 2.0, 1.701536),
        (-267.513, 0.1, None),
        (26.915, 1.0, 1.84666),
        (15.023, 5.26, 1.603112),  # 10
        (-101.063, d11, None),
        (INF, 1.8, None),
        (-68.91, 0.8, 1.688931),
        (13.828, 2.64, 1.84666),
        (39.654, d15, None),  # 15
        (-90.382, 1.0, 1.58306),
        (-205.313, 0.4, None),
        (-190.913, 2.42, 1.51633),
        (-29.325, d19, None),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710931B1/example-6")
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
