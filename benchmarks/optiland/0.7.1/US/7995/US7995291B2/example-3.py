"""Document scanner lens, 6 elements, 31.9 mm, f/4.5, 0.22 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 169.82  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-1.4742, 3.724e-05, -2.226e-05, -3.336e-06, 1.408e-07, 1.505e-08, -5.872e-10, -1.265e-10, 5.953e-12),
    2: (-0.8448, 8.508e-05, -1.993e-05, -2.973e-07, 2.721e-07, -6.425e-09, 2.184e-09, 4.589e-10, -3.891e-11),
    9: (-0.2507, 6.499e-05, -8.047e-05, 4.324e-06, -7.424e-07, -9.456e-10, 2.83e-08, 1.162e-09, -6.86e-10),
    10: (-0.0086, 4.906e-05, -2.943e-05, 1.32e-05, -1.455e-06, -1.642e-07, 2.18e-08, 5.445e-09, -6.412e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.74, 2.07, 1.58364),  # 1
    (8.59, 8.23, None),
    (19.62, 4.55, 1.755),
    (-29.11, 0.96, 1.6668),
    (24.91, 2.17, None),  # 5
    (INF, 0.82, None),
    (51.37, 2.65, 1.834),
    (-64.73, 1.78, None),
    (-22.02, 3.42, 1.53112),
    (-12.82, 12.32, None),  # 10
    (-13.36, 3.0, 1.80518),
    (-29.59, 17.71789, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["m"] = magnification(lens)
print(json.dumps(out))
