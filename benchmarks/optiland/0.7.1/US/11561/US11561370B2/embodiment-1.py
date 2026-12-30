"""Miniature camera lens, 4 elements, 1.87 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.25049, 0.802807, -5.03831, 66.4518, -510.646, 1946.0, -3074.88),
    3: (-70.0785, 0.459343, -9.16699, 80.8623, -563.988, 1850.33, -2493.8),
    4: (24.3843, -1.04588, -2.96786, 29.8288, -548.405, 3105.31, -4974.16),
    5: (79.6255, -0.335511, 1.92769, -29.9257, 90.8357, -13.0703, -17.8777),
    6: (-14.9726, -0.767883, 11.4618, -60.3729, 158.704, -200.99, 93.0516),
    7: (-0.922405, 1.62077, -5.65325, 23.1035, -41.6117, 32.7777, -9.50515),
    8: (-2.15829, -0.902569, 0.920148, -0.375127, 0.0131091, 0.0335168, -0.00677385),
    9: (-5.13648, -0.531484, 0.637673, -0.595682, 0.355957, -0.120424, 0.0174797),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.119302964, None),  # 1
    (0.85691905268, 0.299598334, 1.5445),
    (2.6087552197, 0.216895413, None),
    (-2.64844218448, 0.170620228, 1.6713),
    (-5.19223484586, 0.142551788, None),  # 5
    (-1.04233335616, 0.343394009, 1.5445),
    (-0.489587475158, 0.118626659, None),
    (1.4657445079, 0.246559456, 1.5445),
    (0.53082257153, 0.543724446, None),
    (INF, 0.145, 1.518),  # 10
    (INF, 0.211589564, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11561370B2/embodiment-1")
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
