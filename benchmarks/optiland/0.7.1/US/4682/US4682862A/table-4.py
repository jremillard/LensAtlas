"""Projection lens for a television tube, 65.714 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.094e-06, -1.601e-09, -4.057e-13, 6.501e-16, 5.94e-19, -2.167e-22),
    2: (0.0, -1.809e-06, -1.532e-09, 5.851e-13, 1.435e-15, -1.322e-18, 7.946e-22),
    3: (0.0, 1.837e-06, 5.452e-10, 1.441e-13, -3.674e-16, 1.885e-19, -5.718e-23),
    4: (-1.0, 1.295e-06, 3.826e-10, -3.176e-13, -2.475e-16, 2.419e-19, -1.029e-22),
    7: (0.0, -5.413e-07, -2.915e-09, -1.622e-12, -2.339e-16, 2.514e-18, -6.678e-23),
    8: (0.01, 8.753e-07, -6.176e-10, -3.377e-12, 1.62e-15, -2.098e-20, 1.452e-21),
    12: (0.0, -1.233e-06, 5.939e-10, -9.726e-14, 4.616e-18, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.923, 7.0, 1.492),  # 1
    (149.223, 11.287, None),
    (-48.366, 6.0, 1.492),
    (-54.421, 0.63, None),
    (56.452, 20.0, 1.517),  # 5
    (-122.416, 20.4, None),
    (-528.353, 7.0, 1.492),
    (-92.237, 18.69, None),
    (-34.045, 4.0, 1.517),
    (-42.5, 1.94, 1.412),  # 10
    (INF, 12.7, 1.527),
    (-500.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682862A/table-4")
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
