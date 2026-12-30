"""Zoom lens, 5 elements, 39.02 to 58.99 mm, f/4.5 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (9.24, 14.073903),
    2: (5.89, 23.67835),
    3: (3.14, 35.598994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.9012, -0.00016901, -1.0774e-06, -1.6737e-08, 8.0349e-12),
    7: (0.0, -7.1096e-05, -1.0109e-07, -2.0585e-08, 1.7804e-11),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (20.0, 2.0, 1.492),  # 1
        (21.591, 5.8, None),
        (-174.63, 2.5, 1.58913),
        (-8.989, 0.7, 1.78472),
        (-12.465, d5, None),  # 5
        (-23.545, 3.0, 1.583),
        (-14.443, 3.78, None),
        (-8.722, 1.2, 1.56883),
        (-57.066, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-9")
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
