"""Zoom lens, 6 elements, 37.9 to 6.7 mm, f/1.86 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (25.558, 1.0, 5.0, 4.0, 4.780434),
    2: (12.886, 13.671, 2.265, 6.735, 4.778567),
    3: (1.0, 25.558, 3.555, 5.445, 4.778694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -1.8599e-06, 8.2018e-08, -1.3008e-09, 8.4606e-12, -2.2363e-14),
    7: (0.0, -0.00021529, 7.1478e-06, 5.9554e-07, -5.6172e-08, 1.4442e-09),
    8: (0.0, -0.00044631, 1.0449e-05, -4.8774e-07, 3.7887e-09, 1.2638e-10),
    10: (0.0, 4.8856e-05, 1.6289e-06, 1.6836e-08, -1.3196e-09, 5.0564e-11),
    12: (0.0, 0.0005483, 1.8035e-06, 7.2199e-07, -4.0373e-08, 1.6691e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (21.665, 1.1, 1.84666),  # 1
        (15.821, 1.05, None),
        (17.089, 4.0, 1.713),
        (121.177, d4, None),
        (69.405, 0.9, 1.7725),  # 5
        (5.799, 3.1, None),
        (63.792, 2.4, 1.84666),
        (-52.758, d8, None),
        (INF, d9, None),
        (8.012, 1.1, 1.84666),  # 10
        (5.253, 5.5, 1.67),
        (-5964.804, d12, None),
        (INF, 5.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-44")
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
