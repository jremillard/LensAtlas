"""Miniature camera lens, 7 elements, 4.024 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-10.45, -0.032566, -0.011375, 0.0067624, 0.0083511, -0.0063945, 0.0014621, 0.00013573),
    2: (-3.1598, -0.049699, -0.020408, 0.013599, 0.0068198, 0.00024902, 0.0010773, -4.8391e-05),
    3: (-1.031, -0.038636, -0.014371, -0.01225, 0.0015926, 0.0052915, -0.001472, 0.00025495),
    4: (0.0, -0.050024, -0.0053928, -0.00554, -0.0037101, 0.002199, 0.0035926, -0.0024406),
    5: (-19.266, -0.0032519, 0.00060597, 0.010622, -0.00039204, 0.00050964, 0.0001194, -0.00032902),
    6: (-13.985, -0.015506, 0.0052699, -0.0022527, -0.00018239, 0.00048137, 0.00055775, 0.00013802),
    7: (0.0, -0.15993, 0.0042269, -0.019961, 0.013689, 0.0051728, 0.00057605, -0.0012443),
    8: (-27.654, -0.079765, 0.0093213, 0.0034528, -0.00097608, 0.0004841, 8.7838e-05, 6.6611e-07),
    9: (33.415, -0.018506, 0.024352, -0.0060112, 0.00073523, 0.00025337, 3.7551e-05, -7.9744e-06),
    10: (-3.0494, -0.075908, 0.027377, -0.0020732, 0.00080172, 8.2657e-05, 6.3599e-06, -3.6376e-06),
    11: (28.088, -0.017694, 0.00083585, 0.00037525, 1.5152e-05, 9.1441e-06, -4.6896e-07, -8.137e-07),
    12: (-3.1668, -0.0026557, -0.00032219, -2.3915e-05, 2.4716e-05, 1.4108e-06, -1.0829e-07, -9.1716e-08),
    13: (-2.7209, -0.0021544, -9.0267e-05, 3.166e-05, 2.4057e-06, 1.2627e-07, 1.4088e-09, -3.9727e-09),
    14: (-5.6315, -0.01094, 0.0021285, -0.00018949, 6.6629e-06, 8.5616e-08, 1.0269e-08, 1.6791e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.565, 0.2, 1.6713),  # 1
    (2.944, 0.05, None),
    (2.673, 0.525, 1.8062),
    (42.318, 0.03, None),
    (5.916, 0.317, 1.6509),  # 5
    (6.445, 0.543, None),
    (21.858, 0.5, 1.6713),
    (4.335, 0.189, None),
    (-9.971, 0.916, 1.5352),
    (-1.136, 0.02, None),  # 10
    (13.512, 0.44, 1.5352),
    (3.512, 0.1, None),
    (3.309, 0.557, 1.5352),
    (1.415, 0.952, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.5, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10451848B2/embodiment-2")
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
