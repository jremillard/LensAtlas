"""Miniature camera lens, 4 elements, 2.785 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-6.0124, 0.020607, 0.43988, -3.2414, 9.8585, -17.087, 14.755, -4.5875),
    2: (-71.045, -0.60477, 0.11738, 6.7296, -28.535, 55.074, -52.55, 19.884),
    3: (-21.365, -0.49514, -0.51039, 11.285, -42.866, 82.485, -81.396, 32.663),
    4: (1.488, -0.28751, 0.44608, -1.3484, 7.0813, -18.777, 23.354, -10.92),
    5: (12.338, 0.15757, -0.4577, 0.20827, 1.7853, -4.0681, 3.7094, -1.237),
    6: (-1.7097, 0.34096, -1.1014, 1.963, -2.4043, 2.0005, -0.90318, 0.16032),
    7: (-54.937, -0.36557, 0.072889, 0.13384, -0.076724, 0.011106, 0.0013257, -0.000353),
    8: (-4.6732, -0.27101, 0.22552, -0.14262, 0.060008, -0.015844, 0.0023289, -0.00014333),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.741, 0.734, 1.5444),  # 1
    (-6.506, 0.061, None),
    (2.798, 0.23, 1.661),
    (1.718, 0.375, None),
    (-3.345, 0.838, 1.5444),  # 5
    (-0.805, 0.03, None),
    (2.436, 0.389, 1.5444),
    (0.62, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.366, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11353683B2/embodiment-2")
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
