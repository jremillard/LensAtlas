"""Zoom lens, 7 elements, 68 mm, f/5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.0, -0.012891, 0.000239566, -0.000112052, 4.52586e-06, 1.62802e-06, -1.38921e-07, -2.28338e-09, -5.74513e-10, 8.03253e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.356, 2.29, 1.7725),  # 1
    (31.466, 1.1, None),
    (-27.378, 1.0, 1.80518),
    (-91.855, 0.91, None),
    (14.317, 0.95, 1.76182),  # 5
    (10.478, 1.24, None),
    (111.49, 1.67, 1.54072),
    (-21.43, 1.0, None),
    (INF, 1.02, None),
    (796.648, 2.67, 1.4059),  # 10
    (-12.102, 0.75, None),
    (-9.743, 3.01, 1.5927),
    (-10.067, 3.06, None),
    (-11.5085, 1.3, 1.60311),
    (-1912.072, 33.64185, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874230A/embodiment-1-68-mm")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
