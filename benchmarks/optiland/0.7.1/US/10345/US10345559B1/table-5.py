"""Miniature camera lens, 6 elements, 4.311 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.48835, 0.0023001, -0.0021017, -0.034814, -0.0053234, 0.0071023, 0.025191, -0.027473),
    2: (-4.2628, -0.14336, 0.1101, -0.031525, -0.036077, 0.011933, 0.012125, -0.018397),
    3: (14.104, -0.15877, 0.17946, -0.048542, -0.01569, 0.0087267, 0.0027255, -0.014718),
    4: (4.8068, -0.044214, 0.082098, -0.044079, 0.013369, -0.018176, 0.051662, -0.044362),
    5: (0.0, -0.052603, -0.010595, -0.01428, -0.022012, 0.022496, -0.02487, 0.015635),
    6: (-6.0441, -0.067935, -0.031993, 0.0014245, 0.0049452, -0.012893, 0.008396, -0.0023331),
    7: (-55.095, -0.12804, 0.073298, -0.012467, -0.00015709, 0.0022389, -0.0013493, 0.00021681),
    8: (-39.332, -0.12095, 0.059328, -0.0017639, -0.0021673, -0.00024789, 0.00013846, -8.2925e-06),
    9: (-7.1068, -0.051451, 0.003992, -0.0020494, -0.001166, 0.00069146, -0.00016694, 9.4746e-06),
    10: (0.0, 0.041383, -0.031695, 0.0089767, -0.0015627, 0.00017684, -1.5601e-05, 9.8472e-07),
    11: (-1.3616, 0.021653, -0.015331, 0.005876, -0.00098375, 9.0221e-05, -4.246e-06, 4.826e-08),
    12: (-31.325, 0.005284, -0.008105, 0.0027011, -0.00050737, 5.2842e-05, -2.6894e-06, 5.1921e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.842, 0.448, 1.5439),  # 1
    (5.278, 0.045, None),
    (4.798, 0.233, 1.6448),
    (2.781, 0.435, None),
    (9.881, 0.671, 1.5439),  # 5
    (-4.498, 0.277, None),
    (-4.46, 0.3, 1.902),
    (-10.053, 0.29, None),
    (2.482, 0.572, 1.5352),
    (-124.806, 0.95, None),  # 10
    (-1.491, 0.28, 1.713),
    (-11.209, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.14, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10345559B1/table-5")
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
