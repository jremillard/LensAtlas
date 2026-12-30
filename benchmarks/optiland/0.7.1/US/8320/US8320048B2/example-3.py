"""Projection lens, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0584977, -0.00739995, 0.00119496, -0.000181294, 6.14067e-06, -3.50686e-06, 2.1226e-06, -3.86485e-07, 3.01796e-08, -8.83288e-10),
    2: (-1.0, 0.0224349, 0.0124117, -0.00205302, -0.000135367, 9.26551e-06, 1.65931e-06, 8.12913e-07, -1.79551e-07, 1.29104e-08, -3.53993e-10),
    7: (0.0, 0.0, -0.00213273, 0.0, 0.0251331, 0.0, -0.0262955, 0.0, 0.00984411, 0.0, 0.0),
    8: (0.0, 0.0, 0.0172297, 0.0, -0.0062329, 0.0, 0.0100535, 0.0, -0.00407938, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.919, 1.25, 1.491),  # 1
    (-5.748, 2.88, None),
    (-95.171, 0.41, 1.713),
    (2.783, 3.59, None),
    (INF, 4.8, 1.5163),  # 5
    (INF, 0.62, None),
    (12.284, 1.98, 1.8467),
    (30.325, 2.15, None),
    (-169.476, 1.07, 1.497),
    (-3.481, 0.1, None),  # 10
    (9.239, 0.29, 1.8467),
    (3.081, 0.01, None),
    (3.076, 1.59, 1.5163),
    (-4.364, 4.37, None),
    (INF, 0.53, 1.4875),  # 15
    (INF, 0.002260206, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8320048B2/example-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
