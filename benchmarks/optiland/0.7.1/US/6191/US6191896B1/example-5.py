"""Zoom lens, 8 elements, 4.4 to 11 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d11, d13, d15, d17
    1: (1.1, 7.65, 0.7, 2.8, 0.8, 3.084367),
    2: (3.32, 2.39, 1.75, 1.75, 3.84, 3.033874),
    3: (2.36, 0.8, 2.7, 0.8, 6.38, 2.962565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00064909, 7.1748e-05, -4.90624e-06, 4.28163e-07),
    15: (0.0, 0.00248016, 0.00026701, -5.54809e-05, 4.7009e-06),
}  # fmt: skip


def rows(d2, d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (24.015, 1.0, 1.544274),  # 1
        (7.697, d2, None),
        (12.686, 1.0, 1.697),
        (3.883, 1.32, None),
        (8.543, 1.36, 1.847),  # 5
        (10.008, d6, None),
        (14.544, 1.45, 1.487),
        (-9.023, 0.2, None),
        (4.913, 1.45, 1.487),
        (35.093, 0.7, None),  # 10
        (INF, d11, None),
        (-13.815, 1.0, 1.806672),
        (15.169, d13, None),
        (6.537, 1.42, 1.487),
        (-23.648, d15, None),  # 15
        (INF, 3.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-5")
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
