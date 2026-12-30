"""Zoom lens, 5 elements, 6.2 to 17.5 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (27.096, 3.0, 1.090839),
    2: (12.747, 5.253, 1.091558),
    3: (1.667, 10.203, 1.094017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.9608e-05, 2.188e-06, -8.0228e-09, -7.6205e-10, 4.3686e-12),
    4: (0.0, -0.00015833, -6.5843e-07, 1.9636e-08, -1.7223e-09, -9.022e-12),
    8: (0.0, 0.0040439, 4.7048e-05, 1.3896e-06, 8.5541e-10, 6.5927e-12),
    9: (0.0, 0.0056004, 0.00027703, 3.855e-06, 1.5857e-09, 6.7739e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (65.392, 1.0, 1.61293),  # 1
        (6.877, 3.0, None),
        (29.403, 2.4, 1.84666),
        (208.263, d4, None),
        (INF, 1.8, None),  # 5
        (4.249, 2.9, 1.618),
        (50.171, 1.5, None),
        (-4.854, 1.0, 1.84666),
        (-11.465, d9, None),
        (INF, 4.3, 1.5168),  # 10
        (INF, 2.5, None),
        (INF, 1.2, 1.58913),
        (-14.286, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999324A/embodiment-4")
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
