"""Miniature camera lens, 6 elements, 0.861 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-26.07698, 0.2378338, -0.3389929, 0.3094579, -0.1717778, 0.05706804, -0.01042602, 0.000806833),
    2: (-1.816637, 0.6395066, 1.464898, -16.46253, 100.691, -373.676, 725.1352, -547.9885),
    3: (170.8498, -0.4883793, -0.09328574, -0.9781808, 4.011857, 3.197411e-19, -2.490499e-22, 2.531377e-25),
    4: (15.57436, -0.6320153, 2.513579, -6.521371, 16.20456, -4.961959e-19, 2.854774e-22, -5.508137e-26),
    6: (-1.808118, -0.5524492, 3.204509, -30.48307, 244.89, -1243.961, 3340.361, -3616.847),
    7: (-2.505006, 0.7400462, -5.964003, 9.697633, 103.6501, -852.3414, 2619.806, -2965.546),
    8: (-1.616549, 2.751917, -14.12066, 25.54096, 192.5732, -1740.792, 5643.507, -6700.631),
    9: (4.226397, 1.512948, -3.677822, 1.370159, 48.21261, -271.0777, 664.3953, -624.9709),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.363613438, 0.331, 1.545),  # 1
    (0.711941781, 0.501, None),
    (-8.263307468, 1.1, 1.642),
    (-2.769365156, 0.05, None),
    (INF, 0.207, None),  # 5
    (0.854500552, 0.584, 1.545),
    (-0.558945876, 0.05, None),
    (-0.553573254, 0.236, 1.642),
    (-2.545571391, 0.456, None),
    (INF, 0.21, 1.517),  # 10
    (INF, 0.396, None),
    (INF, 0.4, 1.517),
    (INF, 0.178, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10514523B2/example-6")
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
