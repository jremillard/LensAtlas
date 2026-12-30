"""Projection lens for a liquid crystal light valve, 54.3 mm, F/2.4, second version. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (3.26392, -9.32108e-07, 2.14344e-10, -2.66231e-13, -8.12476e-17),
    14: (11.3124, -1.74325e-06, -1.24408e-09, -1.89063e-13, 1.87837e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (90.598, 8.44, 1.69389),  # 1
    (437.144, 0.5, None),
    (81.682, 3.55, 1.51815),
    (23.44, 34.0, None),
    (46.816, 14.1, 1.69644),  # 5
    (-50.34, 3.56, None),
    (-38.127, 3.37, 1.69389),
    (52.944, 5.67, None),
    (-93.148, 6.5, 1.62542),
    (-33.956, 0.5, None),  # 10
    (218.041, 10.31, 1.68066),
    (-86.691, 49.5, None),
    (478.206, 9.84, 1.49373),
    (165.096, 3.5, None),
    (INF, 1.8, 1.5),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042929A/embodiment-2")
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
