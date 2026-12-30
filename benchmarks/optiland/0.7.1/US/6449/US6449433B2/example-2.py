"""Zoom lens, 15 elements, 7.5 to 50.6 mm, f/2.48 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26, d30
    1: (1.0, 25.513, 1.0, 2.123, 2.695866),
    2: (30.739, 4.405, 5.669, 2.989, 2.706836),
    3: (48.448, 1.0, 4.095, 8.644, 2.722943),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -4.4023e-05, -5.2908e-08, -2.1921e-09),
    20: (0.0, 0.00052117, 4.1505e-06, 9.8968e-08),
}  # fmt: skip


def rows(d5, d12, d22, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (62.012, 1.2, 1.7985),  # 1
        (50.059, 3.893, 1.4931),
        (264.139, 0.1, None),
        (57.561, 2.818, 1.4931),
        (155.066, d5, None),  # 5
        (29.965, 0.8, 1.7545),
        (9.032, 7.57, None),
        (-52.559, 0.8, 1.7545),
        (21.53, 4.134, 1.7985),
        (-18.8, 0.486, None),  # 10
        (-15.91, 0.8, 1.84666),
        (-107.564, d12, None),
        (INF, 0.8, None),
        (13.086, 1.832, 1.8075),
        (84.611, 3.644, None),  # 15
        (15.627, 2.756, 1.7545),
        (-12.357, 0.8, 1.84666),
        (9.111, 0.1, None),
        (7.143, 1.343, 1.5251),
        (13.828, 2.118, None),  # 20
        (31.671, 1.53, 1.7985),
        (-35.431, d22, None),
        (26.961, 0.8, 1.85),
        (9.331, 2.307, None),
        (11.028, 1.289, 1.7985),  # 25
        (14.503, d26, None),
        (-130.604, 1.347, 1.7985),
        (-33.48, 0.858, None),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6449433B2/example-2")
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
