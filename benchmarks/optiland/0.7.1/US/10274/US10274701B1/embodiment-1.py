"""Miniature camera lens, 7 elements, 3.855 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.75452, -0.017844455, 0.065288094, -0.18817452, 0.26399033, -0.21499373, 0.095398473, -0.019148805),
    2: (85.953, -0.11405908, 0.24175051, -0.37793168, 0.34650827, -0.19074781, 0.054090151, -0.009547437),
    3: (8.2017, -0.31895294, 0.51196867, -0.78020934, 0.86132444, -0.64083806, 0.27467165, -0.055421668),
    4: (1.2858, -0.30036334, 0.42982054, -0.78227664, 1.069859, -0.952194, 0.46461239, -0.09809299),
    5: (8.0326, -0.085834575, 0.005823083, -0.063412166, 0.077379213, -0.055393331, 0.015275407, -0.006937605),
    6: (21.615, -0.079623116, 0.009042849, -0.064656991, 0.077192704, -0.055120716, 0.017195443, -0.004853363),
    7: (-132.61, -0.084883811, 0.005015524, -0.062643738, 0.077803093, -0.054545076, 0.017244574, -0.004666897),
    8: (9.6268, -0.10494045, 0.053117381, -0.13263746, 0.093697738, 0.046612617, -0.082612573, 0.025718575),
    9: (-1.1982, 0.026748087, 0.03040159, -0.2566424, 0.39070333, -0.23996719, 0.055052831, -0.001534457),
    10: (-0.80388, 0.088896668, -0.17641883, 0.19228204, -0.11235976, 0.041917556, -0.009192905, 0.001017565),
    11: (-18.986, 0.12268406, -0.21856779, 0.15771037, -0.084812615, 0.023730891, -0.002448076, 1.68e-06),
    12: (-52.061, 0.095687442, -0.0749, 0.018, -0.001659016, 7.18e-05, -7.33e-06, 1.62e-07),
    13: (-0.66608, -0.33343317, 0.14676311, -0.0346, 0.004196828, -0.000126022, -2.34e-05, 1.81e-06),
    14: (-0.7303, -0.30974611, 0.15707901, -0.0649, 0.018179208, -0.00309937, 0.000285122, -1.08e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.945, 0.648, 1.555),  # 1
    (10.694, 0.05, None),
    (3.572, 0.228, 1.6355),
    (1.913, 0.195, None),
    (3.928, 0.398, 1.7351),  # 5
    (6.243, 0.151, None),
    (15.431, 0.518, 1.5449),
    (-4.898, 0.248, None),
    (-1.134, 0.224, 1.6355),
    (-1.47, 0.04, None),  # 10
    (2.496, 0.554, 1.5449),
    (2.761, 0.334, None),
    (2.048877, 0.578, 1.7069),
    (1.501107, 0.301, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.43, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10274701B1/embodiment-1")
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
