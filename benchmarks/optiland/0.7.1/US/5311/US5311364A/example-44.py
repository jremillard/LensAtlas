"""Reproduction lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.030353, -1.7896e-06, 4.13597e-09, -6.21596e-11, 4.1123e-14),
    10: (-0.099744, 4.901e-06, -1.17977e-08, 1.59978e-10, -2.5244e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.99, 5.615, 1.72916),  # 1
    (107.615, 1.0, 1.78472),
    (46.543, 0.1, None),
    (16.109, 4.278, 1.8466),
    (10.328, 12.04, None),  # 5
    (-8.885, 2.744, 1.74077),
    (-12.654, 0.1, None),
    (-138.272, 1.0, 1.68893),
    (70.457, 6.579, 1.72916),
    (-18.857, 26.571, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-44")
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
