"""Zoom lens, 7 elements, 3.6 to 12 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d6, d7, d15, d20
    1: (0.8, 10.7711, 5.4821, 1.0, 0.9492585),
    2: (7.1339, 4.4361, 3.9886, 2.4945, 0.9492731),
    3: (10.5637, 1.0, 1.0, 5.4894, 0.9493124),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.00083801, 5.4288e-06, 3.0505e-08),
    8: (0.0, -0.00071878, -4.2828e-06, -2.4556e-07),
    14: (0.0, 0.00095034, -2.9226e-05, 1.0814e-05),
}  # fmt: skip


def rows(d2, d6, d7, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (17.828, 1.8, 1.48749),  # 1
        (83.6145, d2, None),
        (37.3469, 1.0, 1.7725),
        (3.8729, 2.6, None),
        (28.3615, 1.3, 1.80518),  # 5
        (-254.9822, d6, None),
        (INF, d7, None),
        (8.9772, 2.3, 1.6691),
        (3605.5407, 0.15, None),
        (8.7373, 2.38, 1.67),  # 10
        (-19.6719, 0.1, None),
        (17.7501, 0.7, 1.80518),
        (3.8188, 1.18, None),
        (12.2245, 2.2, 1.6691),
        (-13.7931, d15, None),  # 15
        (INF, 2.9, 1.51633),
        (INF, 1.6, 1.617),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5570234A/embodiment-2")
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
