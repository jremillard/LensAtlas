"""Miniature camera lens, 6 elements, 5.02 mm, f/1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.02872, 0.00581, -0.07546, 0.1114, -0.1197, 0.06404, -0.01292),
    2: (0.0, -0.02332, -0.0197, -0.008639, 0.02121, -0.02367, 0.0155, -0.004017),
    3: (0.0, 0.04465, -0.00659, 0.01054, -0.0001721, 0.0177, -0.01531, 0.003327),
    4: (0.0, 0.04829, -0.07147, 0.08883, -0.09111, 0.05869, -0.01865, 0.002218),
    5: (0.0, -0.1808, 0.04898, -0.03577, 0.04245, -0.01596, 0.003539, -0.0006353),
    6: (0.0, -0.1713, 0.09174, -0.05773, 0.02435, 0.003641, -0.007007, 0.002033),
    7: (0.0, 0.03805, -0.06926, 0.09963, -0.1215, 0.06509, -0.0181, 0.001056),
    8: (0.0, -0.07863, 0.08382, -0.04335, 0.001588, 0.0081, -0.005489, 0.001314),
    9: (0.0, -0.2269, 0.09307, -0.04732, 0.01905, -0.005908, 0.0008398, -4.881e-06),
    10: (0.0, -0.146, 0.03083, -0.006181, 0.0003532, 0.0001673, -2.864e-05, 9.672e-07),
    11: (0.0, -0.02305, 0.005205, 0.0006072, 6.299e-06, -2.724e-05, 2.324e-06, -1.965e-08),
    12: (0.0, -0.02737, 0.009732, -0.001593, 5.875e-05, 9.749e-06, -1.08e-06, 3.212e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.238, 0.543, 1.5348),  # 1
    (-49.092, 0.199, None),
    (-7.363, 0.648, 1.5348),
    (-2.964, 0.102, None),
    (-44.861, 0.241, 1.6503),  # 5
    (3.63, 0.526, None),
    (-4.221, 0.507, 1.6142),
    (-3.27, 0.36, None),
    (2.47, 0.632, 1.5348),
    (2.536, 0.515, None),  # 10
    (-2.872, 0.632, 1.5348),
    (-19.75, 0.1, None),
    (INF, 0.21, 1.5168),
    (INF, 0.589, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11740433B2/table-5")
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
