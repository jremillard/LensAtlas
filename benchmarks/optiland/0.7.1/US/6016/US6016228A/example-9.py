"""Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.061. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d21
    1: (1.0, 21.994, 15.439, 3.903, 2.0, 1.289983),
    2: (10.623, 12.372, 7.106, 10.222, 4.014, 1.29007),
    3: (19.994, 3.0, 1.5, 12.287, 7.555, 1.289521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 4.3107e-05, -1.595e-07, 3.2657e-09, -2.6829e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (47.9309, 4.1132, 1.6968),  # 1
        (304.2787, d2, None),
        (59.1093, 1.2594, 1.60311),
        (15.9873, 4.7799, None),
        (490.2684, 1.4164, 1.51633),  # 5
        (13.5482, 6.0175, None),
        (16.319, 2.976, 1.84666),
        (20.7246, d8, None),
        (INF, d9, None),
        (31.1535, 5.514, 1.72916),  # 10
        (-18.5118, 0.0831, None),
        (-17.3577, 0.8, 1.84666),
        (-79.0486, d13, None),
        (47.4747, 3.5, 1.56384),
        (-23.9047, d15, None),  # 15
        (INF, 21.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.0, 1.51),
        (INF, 1.0, None),
        (INF, 0.8, 1.523),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6016228A/example-9")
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
