"""Miniature camera lens, 6 elements, 3.837 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.87654, -0.032216742, -0.003447532, -0.020371077, 0.019125667, -0.003256952, -0.006486815, -0.005840643),
    2: (3.0532, -0.026488941, -0.090905954, 0.040170169, 0.016081021, -0.026863176, -0.037311446, 0.005066888),
    3: (7.2823, -0.002259945, -0.035559845, -0.0433159, 0.023079837, 0.0001016, 0.022776261, -0.050650832),
    4: (-141.43, -0.05058577, 0.034546624, -0.13104992, 0.05850713, 0.009900028, -0.012021867, 0.001170488),
    5: (-16.895, -0.15757974, 0.023126637, -0.025721241, -0.031648984, 0.085063406, -0.032762898, 0.001226985),
    6: (-11.229, -0.004998359, 0.053379472, -0.13037082, 0.20255384, -0.12332903, 0.033290346, -0.004331161),
    7: (-11.121, 0.008381351, -0.017391429, 0.066331464, -0.05401579, -0.002115351, 0.025286249, -0.008887919),
    8: (768.41, -0.023177132, -0.080788062, 0.12641886, -0.095869889, 0.043201987, -0.006414408, -0.000323563),
    9: (-85.913, 0.15547699, -0.29753182, 0.39285589, -0.43832996, 0.30517488, -0.11624145, 0.017860202),
    10: (-2.0222, -0.095147317, 0.21117337, -0.26282741, 0.17428489, -0.065257896, 0.0127, -0.00098),
    11: (-13.595, -0.095147317, 0.03084478, -0.003195321, 4.54416e-05, 4.13e-05, 1.33e-06, -9.56e-07),
    12: (-9.789, -0.13785002, 0.015923147, -0.002681823, 0.000183661, 2.85e-06, -6.27e-07, -9.73e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.576, 0.265, 1.499),  # 1
    (2.891, 0.052, None),
    (3.354, 0.582, 2.095),
    (15.659, 0.04, None),
    (6.145, 0.224, 1.681),  # 5
    (2.525, 0.191, None),
    (6.62, 0.701, 1.511),
    (-38.875, 0.518, None),
    (-3.596, 0.475, 1.683),
    (-7.046, 0.104, None),  # 10
    (1.673, 0.941, 2.094),
    (1.264, 0.457, None),
    (INF, 0.21, 1.517),
    (INF, 0.451, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795132B2/embodiment-2")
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
