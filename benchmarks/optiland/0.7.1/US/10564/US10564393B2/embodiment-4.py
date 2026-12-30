"""Infrared lens, 4 elements, 2.55 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-15.895, 0.12244, 0.001392, -0.78975, 1.9307, -2.2538, 0.97761),
    3: (133.29, -0.068686, -0.17972, 0.25174, 0.0056603, -1.3463, 1.5373),
    5: (898.32, -0.28479, -0.2345, 0.039083, 0.39625, -1.571, 0.92492),
    6: (-52.962, -0.10908, -0.22483, 0.33456, -0.53176, 0.27576, -0.060225),
    7: (-1.2578, 0.31454, -0.82832, 1.5941, -1.8204, 1.033, -0.23056),
    8: (-3.7344, -0.17236, 0.098428, -0.16756, 0.28909, -0.17648, 0.036051),
    9: (-1.2814, -0.34575, 0.18045, -0.061504, 0.012582, -0.001358, 5.911e-05),
    10: (-3.6924, -0.12059, 0.050285, -0.014408, 0.0019453, -6.9597e-05, -6.0275e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.17, 0.43, 1.6127),
    (10.914, 0.056, None),
    (INF, 0.489, None),
    (32.816, 0.305, 1.6127),  # 5
    (6.774, 0.262, None),
    (-2.234, 0.691, 1.6127),
    (-0.782, 0.022, None),
    (1.203, 0.375, 1.6127),
    (0.595, 0.676, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.4, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564393B2/embodiment-4")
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
