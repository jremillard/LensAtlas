"""Projection lens, 6 elements, 11.4 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.57  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (6.3972, 0.00069066, -1.1468e-05, 2.4488e-07, -2.5913e-09, 1.4982e-11),
    2: (2.6989, 0.00044014, -5.2109e-07, 3.7665e-07, 0.0, 0.0),
    3: (-1.102, -1.6542e-05, 7.2403e-06, 4.8321e-07, 0.0, 0.0),
    4: (-1.5775, 0.00021374, 1.0688e-05, 5.8529e-07, 0.0, 0.0),
    9: (-15.124, -6.4975e-05, 2.6856e-07, -5.452e-09, -7.4682e-11, 3.4106e-14),
    10: (0.087978, 0.00013607, 3.3736e-07, 8.4816e-09, 1.0038e-11, 1.3157e-13),
    11: (0.027252, 5.195e-05, -2.3653e-07, -1.6078e-09, -2.571e-12, -6.7751e-13),
    12: (-68.87, 3.1248e-05, -4.4628e-07, -8.3732e-09, -7.4906e-11, 6.8017e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.883, 3.948, 1.53116),  # 1
    (11.099, 0.1, None),
    (5.273, 2.2, 1.84666),
    (5.35, 3.536, None),
    (INF, 2.334, None),  # 5
    (-5.071, 1.2, 1.84666),
    (146.441, 3.461, 1.816),
    (-9.037, 0.1, None),
    (29.406, 4.716, 1.53116),
    (-9.545, 0.1, None),  # 10
    (17.466, 3.875, 1.53116),
    (-437.397, 0.4, None),
    (INF, 13.0, 1.7433),
    (INF, 0.5, None),
    (INF, 1.1, 1.5),  # 15
    (INF, 0.3, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9696527B2/embodiment-2")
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
