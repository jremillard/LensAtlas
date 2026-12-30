"""Projection lens for a television tube, 81.99 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.11598, -1.3182e-07, -4.938e-10, 4.7255e-14, 1.8457e-17),
    2: (2.87012, -2.3375e-07, -6.1698e-10, 1.8039e-13, -3.4885e-17),
    7: (0.0, 4.1461e-07, 6.9743e-10, 1.1311e-12, -6.679e-16),
    8: (10.98191, 2.1471e-06, 4.4243e-10, 1.8415e-12, -6.677e-16),
    9: (0.48931, -2.749e-06, 3.4343e-09, -2.4653e-12, 8.7469e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.41966, 6.335, 1.4915),  # 1
    (95.944, 18.09, None),
    (INF, 15.0, None),
    (67.49192, 24.342, 1.6031),
    (-87.33557, 3.62, 1.7552),  # 5
    (-163.49488, 11.27, None),
    (-708.77108, 6.596, 1.4915),
    (-134.91412, 33.0, None),
    (-46.45925, 3.172, 1.5),
    (-47.1315, 9.0, 1.435),  # 10
    (INF, 13.0, 1.563),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633757A/table-2")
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
