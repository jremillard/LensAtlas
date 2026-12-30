"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-8.0552, -0.022916, -0.012521, -0.01494, 0.0),
    4: (0.0, 0.06632, 0.020831, 0.0093086, 0.0),
    6: (0.0, 0.028798, -0.0032131, -0.0019396, 0.0),
    7: (1.991, -0.0010405, 0.026707, -0.005066, 0.0),
    8: (-6.0203, -0.033787, -0.0040427, 0.0029, -0.00033624),
    9: (-3.411, -0.042925, 0.0053809, -0.0002953, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (5.2266, 1.2201, 1.6779),
    (-1.8052, 0.2, None),
    (-1.4786, 0.6, 1.6727),
    (33.7345, 0.2093, None),  # 5
    (86.4611, 0.85, 1.62299),
    (-5.1116, 0.4982, None),
    (2.2029, 0.8724, 1.63854),
    (1.9068, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-7")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
