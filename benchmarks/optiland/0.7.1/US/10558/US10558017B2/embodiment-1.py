"""Miniature camera lens, 7 elements, 3.57 mm, f/1.799. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.26565, 0.008276, 0.058618, -0.20171, 0.46028, -0.58432, 0.39477, -0.11356),
    2: (5.2738, -0.22229, -0.045978, 0.72651, -1.326, 1.1412, -0.488, 0.077791),
    3: (-2.8826, -0.20797, -0.049552, 0.73644, -1.296, 1.0986, -0.4543, 0.075975),
    4: (-0.5629, -0.044593, -0.069959, 0.56603, -1.3938, 1.98, -1.5452, 0.53797),
    5: (22.063, -0.049965, 0.018282, -0.31006, 0.55134, -0.60359, 0.19576, 0.054056),
    6: (-14.762, -0.11175, 0.092042, -0.35099, 0.48468, -0.64509, 0.59401, -0.21074),
    7: (7.4874, -0.23868, 0.19735, -0.35511, 0.51031, -0.76705, 0.82343, -0.33978),
    8: (-39.287, -0.22185, 0.15889, -0.12148, 0.056467, 0.010774, -0.016089, 0.0033268),
    9: (12.005, -0.012639, 0.028388, -0.028904, 0.010411, -0.0018561, -8.2665e-07, 3.5025e-05),
    10: (70.464, -0.46332, 0.71809, -1.0007, 0.9885, -0.64261, 0.24233, -0.038903),
    11: (-14.787, -0.1402, 0.21162, -0.27837, 0.19584, -0.090443, 0.025158, -0.0031283),
    12: (-33.629, 0.059237, 0.020232, -0.082228, 0.05381, -0.017608, 0.0029967, -0.00021725),
    13: (-16.211, -0.10986, 0.011312, 0.032894, -0.019458, 0.0048266, -0.00056163, 2.4734e-05),
    14: (-1.3828, -0.17586, 0.082057, -0.030848, 0.0076126, -0.0011051, 8.4206e-05, -2.5513e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.708, 0.449, 1.544),  # 1
    (2.828, 0.057, None),
    (1.283, 0.19, 1.733),
    (1.27, 0.171, None),
    (5.991, 0.626, 1.544),  # 5
    (-2.436, 0.03, None),
    (-3.94, 0.23, 1.64),
    (10.381, 0.265, None),
    (-4.0, 0.409, 1.64),
    (24.364, 0.13, None),  # 10
    (2.464, 0.6, 1.73),
    (-3.086, 0.326, None),
    (-2.200293, 0.25, 1.535),
    (2.289323, 0.175, None),
    (INF, 0.21, 1.516),  # 15
    (INF, 0.483, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10558017B2/embodiment-1")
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
