"""Projection lens, 15 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.0013776, 0.0022566, -0.00019726, -5.5056e-05, 1.2228e-05, -6.1995e-07, -4.0983e-08, 4.4729e-09, -2.6928e-11, -4.8228e-12),
    2: (-3.7978, 0.0022315, 0.0017317, -0.0003038, 1.6022e-05, 7.589e-08, -4.5472e-07, 6.4476e-08, 2.191e-09, -7.7418e-10, 3.2799e-11),
    20: (0.0, 0.0, 0.00315, -0.0014734, 0.00044925, 0.00054372, -0.00047357, 0.00012263, -8.4044e-06, 0.0, 0.0),
    21: (0.0, 0.0, 0.0048895, -0.0035057, 0.0035894, -0.001636, 0.00024538, 4.3317e-05, -1.3315e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.3733, 1.7026, 1.491),  # 1
    (73.5863, 0.5842, None),
    (17.2813, 0.681, 1.72657),
    (7.3851, 2.2682, None),
    (18.4189, 0.5351, 1.75),  # 5
    (5.9519, 2.7435, None),
    (-26.4853, 0.4378, 1.8),
    (6.4624, 1.3149, 1.64507),
    (15.5706, 11.451, None),
    (36.5447, 0.9897, 1.65724),  # 10
    (-23.2883, 9.7291, None),
    (INF, 3.162, None),
    (INF, 2.6245, None),
    (-5.2141, 0.2919, 1.8),
    (-8.0116, 0.073, None),  # 15
    (4.3639, 1.5641, 1.60172),
    (-4.3433, 0.2432, 1.8),
    (4.3433, 1.5796, 1.497),
    (-4.4504, 0.073, None),
    (-8.6169, 0.6567, 1.51007),  # 20
    (-14.726, 0.073, None),
    (12.3332, 1.5806, 1.49),
    (-3.4258, 0.2432, 1.8),
    (4.3433, 1.5084, 1.497),
    (-10.6556, 0.073, None),  # 25
    (8.6473, 1.7195, 1.497),
    (-5.7003, 6.5915, None),
    (INF, 0.2554, 1.5168),
    (INF, 0.01178937, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529033B2/example-9")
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
