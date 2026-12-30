"""Miniature camera lens, 5 elements, 3.7 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.080253, -0.058784, 0.043072, -0.063409, 0.0, 0.0),
    3: (0.0, 0.044557, -0.1264, 0.11003, -0.057058, 0.0, 0.0),
    4: (0.0, -0.045783, -0.021982, 0.03151, -0.025065, 0.0, 0.0),
    5: (0.0, -0.18153, 0.095282, -0.064564, 0.0054469, 0.0, 0.0),
    6: (0.0, -0.048835, 0.021646, 0.024565, -0.018138, 0.0, 0.0),
    7: (0.0, -0.0354, -0.042536, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.04962, 0.027144, -0.11151, 0.06808, -0.021362, 0.0),
    9: (-3.7684, -0.050136, 0.079252, -0.037098, 0.0098133, -0.0010423, 0.0),
    10: (0.0, -0.10316, 0.035685, -0.006273, 0.00050182, 0.0, 0.0),
    11: (-5.5863, -0.080827, 0.0357, -0.010827, 0.0020105, -0.00020879, 9.0077e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-46.31, 0.682, 1.531),
    (-1.645, 0.131, None),
    (3.954, 0.42, 1.651),
    (1.537, 0.262, None),  # 5
    (4.02, 0.71, 1.531),
    (9.969, 0.341, None),
    (-3.955, 0.752, 1.531),
    (-0.89, 0.087, None),
    (6.764, 0.586, 1.531),  # 10
    (0.861, 0.36, None),
    (INF, 0.3, 1.517),
    (INF, 0.818, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304288B2/table-1")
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
