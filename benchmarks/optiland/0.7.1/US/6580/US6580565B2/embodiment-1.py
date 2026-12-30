"""Zoom lens, 10 elements, 8.1 to 28.76 mm, f/2.4 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d17, d21
    1: (1.2, 18.43, 4.88, 2.405643),
    2: (6.34, 7.64, 11.5, 2.405954),
    3: (7.66, 2.35, 20.09, 2.389466),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00064312, -1.1783e-05, -1.638e-07),
}  # fmt: skip


def rows(d2, d8, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (18.982, 4.57, 1.48749),  # 1
        (-334.408, d2, None),
        (49.23, 1.0, 1.834),
        (9.266, 2.88, None),
        (-15.85, 1.0, 1.816),  # 5
        (23.775, 3.16, None),
        (36.32, 2.07, 1.80518),
        (-36.32, d8, None),
        (INF, 0.9, None),
        (10.28, 2.45, 1.60311),  # 10
        (-367.965, 0.21, None),
        (9.035, 2.6, 1.58913),
        (-203.34, 1.28, 1.80518),
        (9.718, 1.72, None),
        (11.848, 2.1, 1.58913),  # 15
        (-80.0, 0.9, 1.6223),
        (8.072, d17, None),
        (15.06, 2.95, 1.48749),
        (-34.119, 1.5, None),
        (INF, 2.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580565B2/embodiment-1")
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
