"""Projection television lens with seven lenses, corrected for color, f = 94.412 mm. Optiland 0.7.1.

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
    4: (-4.70777, 7.2587e-08, -1.3024e-09, 4.6224e-13, -5.6527e-17),
    5: (0.449262, -1.3962e-06, -1.0406e-09, 5.2078e-13, -9.5747e-17),
    10: (23.2748, 1.5035e-06, 1.2597e-09, 1.7379e-13, -3.5285e-16),
    11: (-13.3215, 9.4531e-07, 1.7038e-09, 4.3616e-13, -3.8679e-16),
    12: (-2.05997, -4.6055e-07, 5.3014e-10, -8.7862e-13, 3.6244e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1109.607, 3.0, 1.6242),  # 1
    (200.0, 13.0, 1.6229),
    (-1087.537, 2.0, None),
    (71.966, 8.6151, 1.4934),
    (64.361, 24.721, None),  # 5
    (101.79, 28.0, 1.6229),
    (-65.0, 2.4, 1.7472),
    (-103.096, 8.0, None),
    (INF, 25.761, None),
    (-227.6, 8.55, 1.4934),  # 10
    (-103.701, 26.0, None),
    (-44.785, 3.67, 1.4934),
    (-70.0, 10.9, 1.4446),
    (INF, 13.4, 1.5399),
    (-341.28, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4924244A/table-5")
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
