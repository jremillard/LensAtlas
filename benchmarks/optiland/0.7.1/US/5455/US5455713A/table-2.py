"""Projection lens for a television tube, 127.2 mm, F/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4991.994  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 6.475e-09, -3.9982e-11, -5.0783e-15, -3.6731e-18, -1.3571e-21, 5.4012e-25),
    3: (0.0, 5.5274e-07, 4.1754e-11, 2.9134e-15, 1.2366e-18, -5.2096e-22, -2.6371e-25),
    4: (0.0, -6.0803e-08, 1.4771e-10, -1.0279e-14, 8.1167e-18, 1.165e-21, -9.6519e-25),
    5: (0.0, -3.9656e-07, 1.0623e-10, -1.8164e-14, 4.4396e-18, -6.4033e-23, -2.1545e-25),
    14: (0.0, 1.278e-06, -2.7344e-10, 4.3782e-14, -1.7826e-17, 4.9563e-21, -6.8289e-25),
    15: (0.0, 1.4919e-06, -1.3229e-10, -7.4159e-14, 3.7147e-17, -8.7666e-21, 1.4181e-25),
    16: (0.0, -1.6754e-06, 1.3128e-09, -4.1149e-13, -1.7809e-16, 1.4156e-19, -2.6114e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.0, None),  # 1
    (364.1018, 10.0, 1.49354),
    (315.0393, 13.30089, None),
    (-564.5333, 10.0, 1.49354),
    (443.1041, 3.80988, None),  # 5
    (158.8305, 23.33, 1.66152),
    (-236.7689, 8.47164, None),
    (-690.1444, 6.79, 1.76859),
    (118.3896, 0.06, None),
    (118.8521, 20.86, 1.64129),  # 10
    (-570.6875, 0.18, None),
    (102.2173, 26.11, 1.51872),
    (-229.9412, 5.15133, None),
    (-169.8054, 10.19, 1.49354),
    (-401.101, 61.6438, None),  # 15
    (-61.0496, 5.0, 1.49354),
    (-62.0, 9.1, 1.443),
    (INF, 11.0, 1.519),
    (INF, 0.00264, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5455713A/table-2")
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
