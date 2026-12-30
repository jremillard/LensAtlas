"""Miniature camera lens, 5 elements, 3.01 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-6.8197, 1.0927, -2.2072, 4.1651, -5.9615, 12.343, -32.619, 11.007),
    3: (-0.63828, -0.13716, -0.10691, -5.0718, 41.729, -170.07, 299.36, -178.09),
    4: (99.712, 0.095684, 0.76442, -6.7473, 56.368, -215.24, 372.36, -205.11),
    5: (-128.96, 0.24572, 2.4537, -16.593, 88.738, -189.1, 28.321, 367.34),
    6: (30.811, -0.44765, 3.5907, -39.342, 242.03, -866.09, 1655.7, -1301.2),
    7: (38.109, -0.24522, 0.071326, 2.1857, -15.996, 42.948, -49.453, 21.108),
    8: (1.7525, -0.20315, 0.38543, 0.43253, -3.4724, 6.2349, -4.5305, 1.1921),
    9: (-1.1669, 0.055586, 0.078718, -0.43041, 1.2078, -1.3335, 0.63739, -0.11223),
    10: (-0.3921, 0.038478, 0.024353, 0.017526, -0.022236, 0.0085182, -0.001466, 9.8814e-05),
    11: (-24.52, -0.12509, 0.078906, -0.042296, 0.014749, -0.0031634, 0.0003747, -1.8588e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.2, None),  # 1
    (0.905, 0.371, 1.545),
    (2.665, 0.039, None),
    (-24.945, 0.181, 1.671),
    (17.042, 0.308, None),  # 5
    (-3.494, 0.181, 1.671),
    (-5.33, 0.245, None),
    (-1.892, 0.561, 1.545),
    (-0.812, 0.326, None),
    (-1.68, 0.343, 1.545),  # 10
    (2.415, 0.422, None),
    (INF, 0.11, 1.517),
    (INF, 0.3, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12487435B2/embodiment-4")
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
