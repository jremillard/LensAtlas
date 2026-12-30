"""Zoom lens, 9 elements, 6.9 to 38.8 mm, f/1.41 to 1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.6, 8.315, 3.459, 4.501, 0.1314534),
    2: (9.406, 3.911, 2.5, 5.459, 0.1326051),
    3: (15.23, 1.0, 5.959, 2.0, 0.1313397),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00040016, -1.7286e-06, -3.7067e-08),
    16: (0.0, -0.00069721, -3.3798e-06, -3.7651e-08),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (43.0767, 1.2, 1.80518),  # 1
        (19.556, 4.2, 1.60311),
        (-600.3543, 0.15, None),
        (20.8028, 3.3, 1.65844),
        (127.7478, d5, None),  # 5
        (40.8164, 0.8, 1.6968),
        (6.1997, 2.3, None),
        (-8.3248, 0.7, 1.60311),
        (8.9835, 2.0, 1.84666),
        (86.3663, d10, None),  # 10
        (INF, 1.5, None),
        (8.2684, 4.6, 1.58913),
        (-15.6514, 0.15, None),
        (54.7313, 5.0896, 1.84666),
        (7.8285, d15, None),  # 15
        (7.0945, 4.0, 1.48749),
        (-11.6664, d17, None),
        (INF, 6.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-10")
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
