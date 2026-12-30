"""Miniature camera lens, 7 elements, 5.36 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9097, 0.018463, 0.00069082, 0.015268, -0.056094, 0.10949, -0.12521, 0.082701, -0.029348, 0.0042787),
    2: (14.5874, -0.030563, 0.10881, -0.17602, 0.26609, -0.38896, 0.42595, -0.29221, 0.10895, -0.0167),
    3: (19.1431, -0.040763, 0.16333, -0.25825, 0.35799, -0.48634, 0.54701, -0.40422, 0.16395, -0.02719),
    4: (-0.0987, -0.02395, 0.10218, -0.24473, 0.71977, -1.5861, 2.267, -1.8828, 0.81567, -0.14218),
    5: (-62.3679, 0.0069184, 0.1161, -0.49925, 1.8155, -3.8962, 5.2599, -4.2523, 1.8716, -0.34553),
    6: (1.2622, -0.008135, 0.060984, -0.21186, 0.80151, -1.7831, 2.6105, -2.355, 1.1963, -0.25663),
    7: (-98.9966, -0.11613, -0.00607, -0.017833, 0.037757, 0.027808, -0.2148, 0.39294, -0.31777, 0.099628),
    8: (-27.0789, -0.091469, -0.067036, 0.21082, -0.56912, 1.0002, -1.1181, 0.77532, -0.30475, 0.051895),
    9: (-63.0369, -0.11225, -0.010508, -0.082671, 0.28695, -0.55794, 0.56718, -0.30094, 0.063988, 0.00065515),
    10: (-80.0991, -0.10934, 0.068001, -0.21144, 0.49545, -0.72324, 0.6494, -0.35215, 0.10544, -0.01323),
    11: (-59.9555, -0.10312, 0.0041465, -0.097567, 0.22819, -0.28314, 0.21355, -0.096203, 0.02346, -0.0023517),
    12: (1.8501, -0.012701, -0.05942, 0.070822, -0.0616, 0.038638, -0.015236, 0.0036004, -0.00047312, 2.6736e-05),
    13: (-3.1574, -0.085748, 0.047475, -0.01788, 0.0053289, -0.0011271, 0.00015632, -1.3444e-05, 6.5236e-07, -1.3707e-08),
    14: (-21.8563, -0.051957, 0.022901, -0.0078896, 0.0019519, -0.00034615, 4.2098e-05, -3.2743e-06, 1.4505e-07, -2.7586e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7302, 0.718, 1.547),  # 1
    (49.5932, 0.0537, None),
    (66.6158, 0.24, 1.668),
    (4.9498, 0.177, None),
    (-276.5198, 0.3212, 1.547),  # 5
    (2925.5708, 0.177, None),
    (50.0566, 0.3774, 1.646),
    (139.2841, 0.3526, None),
    (-5.5927, 0.2428, 1.668),
    (-5.7083, 0.4733, None),  # 10
    (-6.0666, 0.3905, 1.547),
    (-3.6678, 0.7098, None),
    (-6.4571, 0.6047, 1.537),
    (3.437, 0.322, None),
    (INF, 0.11, 1.517),  # 15
    (INF, 0.4, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11789238B2/embodiment-2")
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
