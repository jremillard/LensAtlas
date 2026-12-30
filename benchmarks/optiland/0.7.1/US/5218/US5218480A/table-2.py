"""Wide-angle projection lens with a long back distance, 108.24 mm, F/3.68. Optiland 0.7.1.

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
DISTANCE = 1241.61  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.1495e-06, 8.0396e-11, 1.5864e-13, 6.6273e-17, -9.4058e-20, 5.0338e-23),
    10: (0.0, -8.0611e-07, -2.2254e-09, -1.2837e-12, 3.539e-15, 7.9124e-18, -3.2865e-20),
    16: (0.0, 5.8121e-07, 2.1925e-10, -2.1401e-15, -3.6387e-17, 3.7385e-20, -1.0942e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (72.6598, 5.0, 1.49378),  # 1
    (32.9936, 20.2616, None),
    (431.1641, 15.0, 1.62408),
    (-64.833, 3.0, 1.74435),
    (886.8083, 15.701, None),  # 5
    (333.5692, 3.0, 1.8393),
    (26.6827, 14.0, 1.67765),
    (-156.6556, 1.1643, None),
    (-115.3066, 4.0, 1.49354),
    (-126.3225, 1.87, None),  # 10
    (INF, 25.0638, None),
    (-629.796, 12.0, 1.51872),
    (-61.1854, 4.0, 1.74706),
    (INF, 3.7387, None),
    (-191.831, 10.0, 1.49378),  # 15
    (-68.286, 0.2, None),
    (-188.4562, 20.0, 1.51872),
    (-54.0627, 250.0632, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218480A/table-2")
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
