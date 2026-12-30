"""Miniature camera lens, 6 elements, 3.78 mm, f/1.85. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.57264, -0.011516, -0.016148, 0.00039742, -0.012864, 0.0061911, -0.0044756),
    3: (-20.0, 0.023769, -0.062081, 0.019338, -0.012543, 0.0047029, -0.0019432),
    4: (-20.0, 0.040751, -0.017448, 0.014838, -0.023645, 0.019616, -0.004806),
    5: (-13.379, 0.035043, 0.004974, 0.012545, -0.02374, 0.015811, -0.0034066),
    6: (2.1967, -0.065687, -0.015092, 0.017176, -0.015055, 0.0048742, 0.0),
    7: (3.0, -0.020711, -0.025976, 0.0075398, -0.0035202, 6.2696e-05, 0.0),
    8: (-13.766, -0.018028, 0.0043557, -0.020298, 0.013296, -0.0047249, 0.00055041),
    9: (-2.8151, -0.027756, -0.0019219, -0.0013036, -3.0543e-05, 0.00040973, 0.0),
    10: (-14.362, -0.012626, -0.01085, 0.00069276, -9.2504e-05, 2.3287e-05, 0.0),
    11: (-4.0159, -0.040923, 0.014814, -0.010949, 0.0032748, -0.00044348, 2.1094e-05),
    12: (-1.0, -0.099511, 0.014294, 0.00087548, -0.00030421, -8.1816e-06, 2.9742e-06),
    13: (-3.8487, -0.052585, 0.010067, -0.00056669, 2.5118e-06, -7.2109e-06, 7.2296e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.12, None),  # 1
    (2.458, 0.641, 1.544),
    (-4.371, 0.103, None),
    (-22.507, 0.265, 1.634),
    (2.716, 0.449, None),  # 5
    (3.852, 0.5, 1.544),
    (8.483, 0.555, None),
    (-3.101, 0.697, 1.535),
    (-1.127, 0.12, None),
    (2.387, 0.28, 1.607),  # 10
    (2.025, 0.1, None),
    (2.122, 0.28, 1.544),
    (0.942, 0.8, None),
    (INF, 0.28, 1.517),
    (INF, 0.219, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9013807B1/example-11")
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
