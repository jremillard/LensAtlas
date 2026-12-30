"""Projection lens for a television tube, 102.52 mm, F/1.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000528, 0.0, -2.377e-07, 0.0, -3.505e-11, 0.0, 2.927e-15, 0.0, -2.268e-18),
    6: (0.0, 0.0, -2.595e-06, 6.442e-07, -1.939e-10, -4.077e-10, -7.488e-13, 2.327e-13, -8.339e-17, -4.995e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.885, 13.82, 1.49375),  # 1
    (1810.186, 52.74, None),
    (-6542.547, 26.97, 1.60548),
    (-107.071, 0.33, None),
    (74.413, 22.0, 1.49375),  # 5
    (91.968, 47.61, None),
    (-58.153, 5.0, 1.51825),
    (INF, 0.17, None),
    (INF, 6.1, 1.442),
    (INF, 10.9, 1.54212),  # 10
    (5000.0, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682861A/embodiment-1")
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
