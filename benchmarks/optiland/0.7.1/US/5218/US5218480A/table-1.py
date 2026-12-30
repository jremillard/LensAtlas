"""Wide-angle projection lens with a long back distance, 108.6 mm, F/3.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 1242.039  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4966e-06, -1.2247e-10, -3.4536e-14, 1.6546e-16, -8.7797e-20, 1.8616e-23),
    6: (0.0, -7.5901e-09, -6.1143e-10, 6.028e-12, 3.9748e-16, -1.112e-17, 1.3167e-20),
    16: (0.0, 5.4967e-07, 1.6532e-10, 1.3261e-13, -1.9777e-17, 8.8289e-21, -2.2085e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (106.0349, 5.0, 1.49378),  # 1
    (34.6801, 16.7055, None),
    (65.9226, 15.3782, 1.62408),
    (-162.4377, 3.0, 1.74435),
    (47.3852, 2.9332, None),  # 5
    (38.7648, 11.0, 1.49378),
    (108.0509, 19.2033, None),
    (-135.8052, 12.0, 1.65222),
    (-22.9143, 2.0, 1.8108),
    (-85.7226, 1.0, None),  # 10
    (INF, 21.8029, None),
    (-124.4576, 9.0, 1.51872),
    (-54.4326, 4.0, 1.81264),
    (-491.9398, 1.7144, None),
    (-214.1831, 10.0152, 1.49378),  # 15
    (-63.8143, 0.2, None),
    (-1344.129, 23.0473, 1.59142),
    (-60.7625, 250.0, None),
    (INF, 7.5, 1.52458),
    (INF, 0.0087, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218480A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
