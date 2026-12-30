"""Projection lens for a television tube, 68.2 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.278e-06, -2.437e-09, -3.189e-13, 4.675e-16, 4.145e-19, -2.057e-22),
    2: (0.0, -1.06e-06, -2.003e-09, -1.9e-13, 6.56e-16, 3.323e-19, -1.829e-22),
    5: (0.0, 8.704e-07, -3.163e-09, 6.699e-13, 6.784e-16, 3.451e-19, -3.479e-22),
    6: (0.0, 2.129e-06, -1.18e-09, -1.835e-12, 1.491e-15, 9.406e-19, -6.336e-22),
    10: (0.0, -1.233e-06, 5.939e-10, -9.726e-14, 4.616e-18, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (66.258, 7.0, 1.492),  # 1
    (87.397, 17.309, None),
    (81.03, 17.75, 1.589),
    (-93.225, 25.336, None),
    (-333.243, 8.0, 1.492),  # 5
    (-89.717, 21.559, None),
    (-38.754, 3.0, 1.492),
    (-42.0, 1.94, 1.439),
    (INF, 12.7, 1.54),
    (-500.0, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4776681A/table-3")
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
