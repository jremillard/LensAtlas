"""Miniature camera lens, 4 elements, 3.78 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.55929, 0.314938, -0.223212, -0.0839163, 0.534268, -0.985804, 0.187632),
    2: (-9.81109, 0.0981846, 0.0122059, -1.22161, 3.06922, -4.49957, 2.87282),
    4: (0.0, 0.397738, -0.264111, -0.189548, 0.0245211, 3.23607, -4.36902),
    5: (-0.350582, 0.388578, -0.210808, 0.634909, -0.984493, 2.35679, -0.926722),
    6: (-0.298741, -0.170023, -0.245176, 0.928091, -2.05715, 2.7673, -2.23239),
    7: (-0.792197, -0.0410808, 0.0525558, -0.338048, 0.619035, -0.202998, -0.0699863),
    8: (-2.65213, -0.105587, 0.0347181, 0.00859769, -0.00615059, 0.00115765, -7.64029e-05),
    9: (-3.53009, -0.16411, 0.0745637, -0.0284471, 0.0069484, -0.000846902, 3.81769e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.17915, 0.516, 1.544),  # 1
    (-8.1272, 0.002, None),
    (INF, 0.048, None),
    (-4.5412, 0.25, 1.634),
    (4.3865, 0.535, None),  # 5
    (-1.05064, 0.506, 1.544),
    (-0.929, 0.714, None),
    (-8.6323, 0.338, 1.535),
    (3.0953, 0.4, None),
    (INF, 0.6, 1.516),  # 10
    (INF, 0.343, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/embodiment-3")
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
