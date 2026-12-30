"""Projection television lens with seven lenses, corrected for color, f = 93.869 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 1008.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-4.63485, 9.0648e-08, -1.3186e-09, 4.6609e-13, -5.4174e-17),
    5: (0.5645, -1.4683e-06, -1.1313e-09, 5.6525e-13, -1.0904e-16),
    10: (14.931, 1.1129e-06, 1.6663e-09, 2.1983e-13, -4.4776e-16),
    11: (-7.97487, 8.9574e-07, 1.8331e-09, 5.5398e-13, -4.9159e-16),
    12: (-2.6627, -1.2661e-06, 7.0506e-10, -7.5303e-13, 2.8693e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1144.057, 3.0, 1.6242),  # 1
    (200.0, 13.0, 1.6229),
    (-870.202, 2.0, None),
    (71.254, 8.6151, 1.4934),
    (65.501, 26.387, None),  # 5
    (97.203, 28.0, 1.6229),
    (-65.0, 2.4, 1.7472),
    (-108.879, 8.0, None),
    (INF, 24.006, None),
    (-185.615, 7.35, 1.4934),  # 10
    (-95.741, 26.0, None),
    (-44.698, 3.67, 1.4934),
    (-70.0, 10.9, 1.4446),
    (INF, 13.4, 1.5399),
    (-341.28, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4924244A/table-6")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
