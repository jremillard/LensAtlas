"""Camera lens, 5 elements, 16.1682 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.789, -0.0006707, -4.672e-06, 4.026e-09, 2.363e-09, -9.123e-11),
    2: (0.157, -0.0009372, -8.702e-06, 3.886e-08, 4.781e-09, -3.73e-10),
    9: (-34.5, -0.001922, -1.81e-05, 1.429e-06, -1.064e-07, 3.891e-09),
    10: (-94.6, -0.0002684, -6.252e-05, 4.908e-06, -1.734e-07, 2.805e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.7194, 2.1629, 1.6),  # 1
    (6.9792, 2.8985, None),
    (INF, 4.0139, None),
    (10.6907, 2.8794, 1.62),
    (57.9895, 1.3246, None),  # 5
    (10.4606, 4.0, 1.62),
    (-14.5603, 3.8277, 1.73),
    (93.2907, 2.1854, None),
    (-27.315, 4.7564, 1.69),
    (15.6972, 0.5665, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 1.5452, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-29")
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
