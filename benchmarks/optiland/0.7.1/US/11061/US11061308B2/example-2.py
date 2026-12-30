"""Projection zoom lens, 9 elements, 5.18 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6
    1: (3.24,),
    2: (3.1,),
    3: (3.46,),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.3857e-05, -7.4869e-09, 3.7381e-12),
    2: (0.0, -8.5468e-06, 4.2432e-08, -6.1728e-11),
    18: (-5.7661, -1.8813e-06, 4.8186e-09, -7.3622e-12),
    19: (-0.5864, 3.3312e-05, -3.6921e-08, 9.3453e-11),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (566.207, 3.0, 1.53116),  # 1
        (27.748, 9.77, None),
        (60.64, 1.8, 1.8515),
        (15.564, 11.35, None),
        (-43.254, 2.0, 1.84666),  # 5
        (-305.669, d6, None),
        (INF, 45.0, 1.51633),
        (INF, 2.0, None),
        (33.199, 3.8, 1.62004),
        (739.014, 0.1, None),  # 10
        (23.847, 3.68, 1.80518),
        (-69.862, 1.2, 1.8515),
        (25.546, 2.0, None),
        (INF, 12.02, None),
        (33.473, 8.0, 1.497),  # 15
        (-12.868, 1.3, 1.85896),
        (-267.095, 4.02, None),
        (27.946, 9.0, 1.497),
        (-14.863, 3.0, None),
        (INF, 23.0, 1.51633),  # 20
        (INF, 3.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11061308B2/example-2")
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
