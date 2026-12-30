"""Projection lens, 32 elements, 5.695 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 52
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 4.387e-06, -2.3855e-09, 1.2418e-12, -2.2387e-16, 0.0),
    38: (0.0, 1.8717e-05, -2.9859e-08, 4.1374e-11, -4.0688e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.772, 6.105, 1.834),  # 1
    (50.692, 7.588, None),
    (60.46, 4.522, 1.91082),
    (40.91, 17.025, None),
    (706.256, 6.16, 1.80835),  # 5
    (78.641, 7.027, None),
    (221.447, 4.027, 1.80518),
    (36.717, 14.146, None),
    (-252.189, 2.391, 1.80518),
    (53.324, 17.702, None),  # 10
    (-27.506, 2.675, 1.84666),
    (-101.451, 7.298, None),
    (-65.006, 10.126, 1.9165),
    (-43.301, 1.204, None),
    (-321.078, 13.1, 1.8061),  # 15
    (-63.424, 0.2, None),
    (106.234, 8.768, 1.8061),
    (INF, 71.677, None),
    (-103.379, 1.743, 1.6727),
    (41.507, 3.467, None),  # 20
    (54.052, 8.572, 1.437),
    (-53.524, 0.3, None),
    (70.504, 6.439, 1.437),
    (-107.423, 2.0, None),
    (67.884, 2.026, 1.834),  # 25
    (32.156, 7.604, None),
    (62.724, 8.486, 1.437),
    (-94.843, 0.3, None),
    (68.543, 12.803, 1.437),
    (-42.31, 0.3, None),  # 30
    (-65.994, 2.536, 1.834),
    (214.684, 0.3, None),
    (51.951, 11.769, 1.437),
    (-53.122, 0.476, None),
    (-150.314, 2.467, 1.68893),  # 35
    (28.266, 13.094, None),
    (200.231, 8.68, 1.80835),
    (-43.913, 3.5, None),
    (105.456, 5.794, 1.80518),
    (-183.801, 5.317, None),  # 40
    (71.508, 4.563, 1.8042),
    (274.312, 7.685, None),
    (INF, 16.681, None),
    (-27.113, 5.02, 1.5168),
    (-21.22, 1.944, None),  # 45
    (-21.517, 1.66, 1.64769),
    (63.05, 8.154, None),
    (-49.179, 7.646, 1.80518),
    (-26.482, 16.367, None),
    (-198.687, 8.119, 1.5168),  # 50
    (-35.258, 45.643, None),
    (INF, 1.192, None),
    (47.074, 7.095, 1.437),
    (-43.558, 2.618, None),
    (-36.725, 1.639, 1.801),  # 55
    (44.086, 1.308, None),
    (36.309, 8.955, 1.437),
    (-35.109, 1.367, None),
    (66.048, 4.08, 1.59282),
    (-182.818, 10.502, None),  # 60
    (-25.044, 1.75, 1.834),
    (162.89, 3.362, None),
    (-279.375, 8.584, 1.55032),
    (-27.866, 6.489, None),
    (383.777, 6.394, 1.80518),  # 65
    (-53.648, 21.946, None),
    (INF, 26.0, 1.5168),
    (INF, 4.0, None),
    (INF, 3.0, 1.48749),
    (INF, 1.5, None),  # 70
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11409191B2/example-5")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
