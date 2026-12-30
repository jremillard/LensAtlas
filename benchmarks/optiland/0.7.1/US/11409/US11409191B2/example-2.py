"""Projection lens, 30 elements, 7.968 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 48
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.32058, 3.238e-06, -1.099e-09, 4.9934e-13, -3.2583e-17, 0.0),
    34: (0.0, 1.8755e-05, -2.9859e-08, 4.1577e-11, -4.0688e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (106.261, 7.9, 1.70154),  # 1
    (56.346, 17.899, None),
    (100.814, 5.7, 1.834),
    (48.795, 11.064, None),
    (190.657, 9.1, 1.83404),  # 5
    (34.432, 18.161, None),
    (232.875, 3.0, 1.834),
    (49.922, 16.701, None),
    (-32.566, 3.0, 1.84666),
    (-407.042, 9.245, None),  # 10
    (-70.834, 9.185, 1.91082),
    (-51.628, 3.33, None),
    (-280.688, 15.122, 1.90366),
    (-63.782, 0.3, None),
    (119.959, 8.3, 1.834),  # 15
    (424.806, 92.904, None),
    (145.365, 1.9, 1.60342),
    (35.888, 2.909, None),
    (44.156, 8.576, 1.437),
    (-79.169, 1.889, None),  # 20
    (52.565, 7.048, 1.437),
    (-244.231, 6.704, None),
    (119.405, 2.3, 1.8061),
    (33.445, 6.741, None),
    (57.398, 13.455, 1.437),  # 25
    (-31.759, 2.458, None),
    (-35.781, 2.4, 1.8061),
    (-73.758, 1.001, None),
    (51.735, 13.186, 1.437),
    (-46.797, 2.693, None),  # 30
    (-53.685, 2.4, 1.62004),
    (35.438, 9.756, None),
    (432.749, 7.971, 1.80835),
    (-43.924, 3.0, None),
    (105.769, 5.549, 1.85478),  # 35
    (5665.909, 3.0, None),
    (56.63, 7.28, 1.80518),
    (447.641, 6.653, None),
    (INF, 21.086, None),
    (-36.292, 3.387, 1.5168),  # 40
    (-34.551, 2.19, None),
    (-32.402, 1.9, 1.8061),
    (180.804, 8.372, None),
    (-39.015, 7.939, 1.91082),
    (-29.049, 15.719, None),  # 45
    (-19257.433, 10.907, 1.58913),
    (-46.615, 55.715, None),
    (INF, 14.65, None),
    (-561.236, 5.577, 1.437),
    (-37.861, 4.374, None),  # 50
    (-33.539, 1.7, 1.8061),
    (76.892, 0.7, None),
    (43.897, 8.872, 1.437),
    (-42.213, 4.772, None),
    (92.64, 6.167, 1.59282),  # 55
    (-92.912, 10.029, None),
    (-27.394, 2.3, 1.8061),
    (350.203, 3.046, None),
    (-1397.982, 13.087, 1.55032),
    (-34.006, 0.3, None),  # 60
    (281.555, 8.032, 1.80518),
    (-90.252, 48.897, None),
    (INF, 42.0, 1.5168),
    (INF, 4.0, None),
    (INF, 3.0, 1.48749),  # 65
    (INF, 1.5, None),  # 66
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11409191B2/example-2")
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
