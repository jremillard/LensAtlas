"""Miniature camera lens, 5 elements, 1.8942 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.001243, -5.12e-05, -1.966e-05, 1.343e-05, -1.441e-06),
    4: (-164.364, 0.002514, -0.0005718, 0.0004702, -9.439e-05, 8.644e-06),
    8: (-0.288, -0.000548, -0.038, 0.055, -0.044, 0.013),
    10: (4.605, -0.045, 0.047, -0.013, -0.0005787, 0.000894),
    11: (-0.432, -0.046, 0.061, -0.055, 0.043, -0.015),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.51, 0.943, 1.72),  # 1
    (2.733, 1.635, None),
    (-273.841, 3.289, 1.66),
    (62.909, 2.156, None),
    (4.973, 3.277, 1.61),  # 5
    (-4.973, 0.231, None),
    (INF, -0.131, None),
    (3.441, 1.602, 1.54),
    (-2.592, 0.09, None),
    (-5.675, 0.412, 1.64),  # 10
    (2.614, 1.2, None),
    (INF, 0.21, 1.52),
    (INF, 0.54, None),
    (INF, 0.4, 1.5),
    (INF, 0.2, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009681B2/table-1")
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
