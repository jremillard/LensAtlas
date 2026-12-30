"""Projection lens, 7 elements, 6.2 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (3.0975, 0.012541, -0.0021932, -2.692e-05, 2.136e-05, 6.4975e-06, 2.7751e-08, -1.1562e-07, -2.0856e-08, -1.1623e-09, 2.1241e-10, 8.3189e-11, -3.0606e-13, 2.6808e-12),
    2: (-1138401.0, 0.011279, -0.00066282, -0.00025233, -8.0203e-05, 2.1792e-05, 9.3111e-06, 4.7662e-07, -3.3828e-07, -1.2945e-07, -2.1756e-08, 2.052e-09, 4.2117e-09, -4.5874e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.87, 1.0, 1.491),  # 1
    (-1063.593, 2.86, None),
    (16.949, 0.8, 1.8348),
    (3.69, 0.2, None),
    (4.684, 2.0, 1.8467),  # 5
    (33.361, 2.45, None),
    (-6.759, 2.0, 1.834),
    (-5.04, 0.5, None),
    (-21.28, 0.8, 1.8467),
    (9.005, 2.5, 1.497),  # 10
    (-8.452, 1.0, None),
    (15.82, 2.5, 1.7725),
    (-20.89, 2.69, None),
    (INF, 11.5, 1.9037),
    (INF, 2.1, 1.5163),  # 15
    (INF, 0.00474128, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-21")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
