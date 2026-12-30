"""Miniature camera lens, 6 elements, 1.377 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0019742, -0.00011365, 2.2153e-06, 8.9141e-09, 0.0),
    4: (0.0, -0.0017627, 0.0014991, -0.00053758, 9.0122e-05, -6.8962e-06),
    5: (0.0, -0.0038751, 0.00052056, -0.00012901, 7.6716e-06, 0.0),
    6: (0.0, 0.00054741, 7.5972e-05, -1.1282e-05, 1.1587e-06, 0.0),
    8: (0.0, 0.0037729, -0.00029689, 0.00025032, -2.7452e-05, 0.0),
    9: (0.0, 0.022115, -0.005375, 0.0013425, -0.00014308, 0.0),
    10: (0.0, -0.0022913, -0.0056631, 0.0013669, -0.00019033, 0.0),
    11: (0.0, -0.02198, 0.00062264, -2.9195e-05, -1.7161e-05, 0.0),
    12: (0.0, -0.0068361, -8.8852e-05, 6.7149e-05, -4.5116e-06, 0.0),
    13: (0.0, 0.0070981, 0.00029177, -1.9359e-05, 1.5074e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.873, 1.5, 1.7725),  # 1
    (5.469, 2.639, None),
    (5000.0, 0.71, 1.544),
    (2.843, 2.625, None),
    (-4.945, 2.0, 1.64),  # 5
    (-3.9, 3.122, None),
    (INF, 0.894, None),
    (4.906, 1.7, 1.544),
    (-3.541, 0.497, None),
    (-7.578, 0.64, 1.64),  # 10
    (2.818, 0.282, None),
    (3.526, 2.9, 1.59201),
    (-3.077, 0.16, None),
    (INF, 0.7, 1.5168),
    (INF, 2.138, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838178B2/table-21")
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
