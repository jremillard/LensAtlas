"""Projection lens for a television tube, wide angle, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 701.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.7652, -5.2558e-07, -1.3265e-09, -2.8979e-13, 3.1657e-16),
    2: (-3.748, -4.5675e-07, -9.1198e-10, -1.3062e-13, 3.4793e-16),
    5: (-4555.89, 1.4793e-06, -1.8907e-09, 1.8922e-12, -5.3263e-16),
    6: (-37.727, 3.6028e-07, 8.2319e-10, 1.7245e-14, 1.8408e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.4536, 9.745, 1.4936),  # 1
    (100.427, 19.175, None),
    (74.577, 17.3, 1.5909),
    (-113.749, 23.66, None),
    (633.047, 5.012, 1.4936),  # 5
    (-155.56, 23.0, None),
    (-38.221, 3.0, 1.51827),
    (-100.0, 4.2, 1.41),
    (INF, 12.4, 1.5401),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5029993A/table-9")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["focus"] = None  # this program cannot calculate it
print(json.dumps(out))
