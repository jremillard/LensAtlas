"""Projection lens for a television tube, 139.1 mm, F/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3353.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.5121901e-07, -1.0974252e-11, -1.2666195e-15, -1.9597814e-19),
    2: (0.0, 2.1387507e-08, 8.2029713e-13, -5.913156e-16, -1.1392936e-19),
    3: (0.0, 6.1059933e-07, -7.67832e-11, 6.7662864e-15, -1.3181279e-19),
    4: (0.0, 4.1216113e-07, -7.4671053e-11, 6.3753801e-15, -2.8132982e-19),
    12: (0.0, -7.5965096e-07, 3.1655739e-11, -6.1771881e-16, 1.9545892e-20),
    13: (0.0, -4.0194295e-07, -1.0225428e-11, 3.5428137e-14, -1.1481523e-17),
    14: (0.0, 1.0446466e-07, -1.6948798e-10, 9.3757217e-14, -1.969995e-17),
    15: (0.0, -3.2063855e-09, -3.5672285e-11, 4.6550273e-15, 3.8694328e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (231.75, 9.0, 1.49217),  # 1
    (3799.33, 32.46, None),
    (-102.49, 8.0, 1.49217),
    (-111.54, 14.23, None),
    (INF, 4.5, 1.60422),  # 5
    (164.61, 3.18, None),
    (126.42, 38.48, 1.61656),
    (-153.33, 4.5, 1.68733),
    (-3689.56, 0.98, None),
    (109.24, 22.5, 1.61668),  # 10
    (-1578.56, 36.13, None),
    (-561.78, 7.0, 1.49217),
    (-258.07, 40.72, None),
    (-61.097, 4.9, 1.49217),
    (4171.73, 5.4, None),  # 15
    (INF, 6.5, 1.54212),
    (INF, 4.81, 1.43),
    (INF, 5.75, 1.57125),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5212597A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
