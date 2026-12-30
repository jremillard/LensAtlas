"""Projection lens, 9 elements, 20.06 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (27.099756, 6.30158e-06, -4.79976e-09, 2.95832e-12, -4.17643e-16),
    2: (9.456317, 5.99491e-06, -7.56318e-09, 6.8271e-12, -2.17979e-15),
    17: (-29.508077, 5.57801e-06, -1.69219e-08, -6.53153e-12, 1.35063e-14),
    18: (30.0, 7.78203e-06, -1.05712e-08, -7.71268e-12, 1.46458e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (200.38649, 6.5, 1.49091),  # 1
    (165.43377, 0.3, None),
    (79.64856, 2.0, 1.744),
    (34.1241, 6.02, None),
    (63.80568, 2.0, 1.713),  # 5
    (41.19482, 2.99, None),
    (66.05494, 2.0, 1.56384),
    (38.54791, 55.0, None),
    (41.34907, 3.5, 1.71736),
    (-1315.30505, 3.05, None),  # 10
    (INF, 25.6, None),
    (-29.1936, 2.41, 1.78472),
    (31.93897, 12.85, 1.6968),
    (-56.76985, 0.5, None),
    (48.11803, 15.0, 1.63854),  # 15
    (-69.68377, 0.3, None),
    (88.42674, 2.82, 1.49091),
    (700.45438, 6.0, None),
    (INF, 38.0, 1.5168),
    (INF, 9.147179, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973848A/embodiment-5")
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
