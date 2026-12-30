"""Copying lens, 1:1, 150 mm, F/7, four lenses with aspheres. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -7.5157e-07, -8.2159e-10, 4.7522e-12, -5.9646e-14, 3.7999e-16, -2.1847e-18, 4.7651e-21),
    8: (0.0, 7.5157e-07, 8.2159e-10, -4.7522e-12, 5.9646e-14, -3.7999e-16, 2.1847e-18, -4.7651e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.212, 5.8, 1.6583),  # 1
    (59.295, 0.3, None),
    (26.175, 3.24, 1.76182),
    (20.603, 8.31, None),
    (INF, 8.31, None),  # 5
    (-20.603, 3.24, 1.76182),
    (-26.175, 0.3, None),
    (-59.295, 5.8, 1.6583),
    (-34.212, 282.189, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5050973A/embodiment-2")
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
