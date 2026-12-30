"""Miniature camera lens, 4 elements, 4.446 mm, f/2.81. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.94982, -0.005644, 0.03561, -0.03956, -0.02871, 0.1141, -0.09605, 0.008473, 0.006691),
    2: (-96.0, -0.000887, -0.09577, 0.01665, -0.04068, 0.02096, -0.05474, 0.1138, -0.04779),
    3: (-50.97, -0.02177, -0.02011, -0.1002, 0.09412, -0.08467, -0.02669, 0.1855, -0.08665),
    4: (-11.61, 0.03178, -0.08207, 0.2156, -0.1472, -0.05947, 0.05558, 0.08834, -0.05218),
    5: (8.981, -0.005115, -0.04239, 0.03183, 0.05488, -0.08082, -0.008089, 0.0534, -0.02267),
    6: (-49.18, -0.208, 0.01771, 0.08272, -0.02521, -0.014, 0.00526, 0.00759, -0.003225),
    7: (-91.0, -0.1891, -0.02846, -0.008073, 0.01878, 0.01145, -0.002529, -0.00126, 6.732e-05),
    8: (-9.124, -0.1004, 0.03012, -0.02578, 0.02373, -0.01471, 0.002159, 0.001422, -0.000437),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.897, 0.807, 1.531),  # 1
    (42.323, 0.102, None),
    (7.582, 0.479, 1.614),
    (3.172, 0.842, None),
    (-25.003, 0.726, 1.531),  # 5
    (-2.418, 0.626, None),
    (INF, 0.49, 1.51),
    (1.616, 0.5, None),
    (INF, 0.145, 1.516),
    (INF, 0.291, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116014B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
