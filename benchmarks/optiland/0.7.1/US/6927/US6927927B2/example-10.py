"""Miniature camera lens, 3 elements, 3.469 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.67369, 0.023941, -0.00024142, 0.00087227),
    2: (1.0, 0.083403, 0.0009846, 0.049924),
    4: (0.8973, -0.011614, -0.022756, 0.0082323),
    5: (-0.7313, 0.034068, -0.014733, 0.00056763),
    6: (-1.0, -0.047058, -0.0090811, 0.001918),
    7: (-0.6487, -0.086078, 0.014913, -0.0018277),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.8, 1.322, 1.5834),  # 1
    (1.595, 0.741, None),
    (INF, 0.442, None),
    (5.686, 1.686, 1.53048),
    (-1.141, 0.1, None),  # 5
    (18.824, 1.026, 1.5834),
    (2.039, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 0.7614022, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-10")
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
