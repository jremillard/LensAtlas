"""Miniature camera lens, 5 elements, 2.295 mm, f/2.288. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-79.625, -0.001006, 1.1082, -36.556, 487.54, -3961.2, 20228.0, -63492.0, 112080.0, -85312.0),
    2: (44.98, -0.28345, 0.25183, -3.2766, 23.274, -96.548, 227.23, -237.29, -36.466, 202.61),
    3: (-99.0, -0.43765, 1.3179, -13.792, 85.526, -351.76, 939.73, -1552.1, 1432.4, -571.7),
    4: (199.96, -0.62346, 1.4516, -3.2317, 2.2713, 5.1019, -14.562, 13.988, -5.2393, 0.35882),
    5: (1.1326, -1.6113, 5.2215, -3.4673, -24.846, 94.669, -166.38, 163.95, -86.428, 18.956),
    6: (-59.456, -1.3134, 4.9309, -13.118, 24.192, -30.133, 24.657, -12.497, 3.495, -0.39958),
    7: (-1.2657, 0.63862, -1.3996, 2.0283, -2.0413, 1.4073, -0.63151, 0.16892, -0.022724, 0.00088527),
    8: (-2.3208, 0.19297, 0.0056643, 0.042551, -0.409, 0.64562, -0.46784, 0.17823, -0.034792, 0.0027542),
    9: (-2.2693, -0.22769, 0.12687, -0.15524, 0.12006, -0.053544, 0.015401, -0.0028884, 0.000319, -1.5496e-05),
    10: (-2.198, -0.12752, 0.0061817, 0.029006, -0.018977, 0.0063799, -0.001299, 0.00016002, -1.0901e-05, 3.1167e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.907, 0.457, 1.5444),  # 1
    (-4.711, 0.215, None),
    (-1273.571, 0.519, 1.5444),
    (2839.786, 0.201, None),
    (-1.538, 0.2, 1.67),  # 5
    (-4.183, 0.03, None),
    (-7.328, 0.533, 1.5444),
    (-0.959, 0.03, None),
    (0.674, 0.333, 1.5346),
    (0.483, 0.672, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.474, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12158564B2/embodiment-4")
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
