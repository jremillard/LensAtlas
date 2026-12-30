"""Zoom lens, 7 elements, 68 mm, f/5.56. Optiland 0.7.1.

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
    14: (0.0, -0.00371996, 3.4091e-05, -4.55367e-06, -1.95646e-06, -1.52837e-07, -4.98309e-09, 5.41664e-09, -1.80826e-10, -7.28195e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.782, 2.43, 1.7725),  # 1
    (36.709, 1.03, None),
    (-34.887, 1.0, 1.80518),
    (-90.237, 1.41, None),
    (16.553, 1.0, 1.76182),  # 5
    (12.451, 1.19, None),
    (389.107, 1.48, 1.60311),
    (-28.382, 1.0, None),
    (INF, 1.04, None),
    (-204.608, 3.0, 1.4059),  # 10
    (-52.996, 4.73, None),
    (-19.019, 3.34, 1.717),
    (-15.005, 4.23, None),
    (-14.10555, 1.6, 1.60311),
    (-128.506, 29.46879, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874230A/embodiment-3-68-mm")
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
