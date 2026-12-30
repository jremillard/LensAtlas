"""Miniature camera lens, 7 elements, 3.994 mm, f/1.57. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.812, 0.0136, 0.0311, -0.0769, 0.1226, -0.1099, 0.0531, -0.0116, 0.0005, 0.0),
    2: (-6.6917, -0.0631, 0.0174, 0.0714, -0.1648, 0.1763, -0.1086, 0.0376, -0.0059, 0.0),
    3: (-14.579, -0.0707, 0.0068, 0.1319, -0.2129, 0.173, -0.0715, 0.0127, -0.0005, 0.0),
    4: (-0.188, -0.0614, -0.0138, 0.3338, -0.7392, 0.9251, -0.6781, 0.276, -0.0477, 0.0),
    5: (0.0, -0.0572, 0.0435, -0.1733, 0.2724, -0.2421, 0.0931, -0.0042, -0.0038, 0.0),
    6: (0.0, -0.1356, -0.0309, 0.2183, -0.5547, 0.6931, -0.486, 0.1856, -0.0304, 0.0),
    7: (30.023, -0.2107, 0.0007, 0.1568, -0.2854, 0.2586, -0.1154, 0.0236, -0.0019, 0.0),
    8: (-99.0, -0.1858, -0.0192, 0.2616, -0.4111, 0.3392, -0.1538, 0.0357, -0.0033, 0.0),
    9: (-98.995, -0.2935, 0.5043, -0.5157, 0.2657, -0.0658, 0.0056, 0.0005, -8e-05, 0.0),
    10: (-0.0701, -0.0775, 0.2223, -0.2703, 0.1529, -0.0452, 0.0073, -0.0006, 2e-05, 0.0),
    11: (-97.878, 0.1479, -0.1956, 0.1288, -0.0598, 0.0172, -0.0028, 0.0002, -8e-06, 0.0),
    12: (1.4166, 0.1234, -0.1416, 0.087, -0.0341, 0.0088, -0.0014, 0.0001, -4e-06, 0.0),
    13: (9.5503, -0.2864, 0.1096, 0.0149, -0.0214, 0.0064, -0.0009, 6e-05, -2e-06, 0.0),
    14: (-1.2786, -0.3076, 0.1777, -0.0626, 0.0143, -0.0022, 0.0002, -1e-05, 5e-07, -7e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.797739, 0.640884, 1.5441),  # 1
    (3.742203, 0.119077, None),
    (3.057321, 0.22, 1.6612),
    (2.795092, 0.393079, None),
    (10.62153, 0.464034, 1.5441),  # 5
    (9.026562, 0.1, None),
    (7.987624, 0.36214, 1.5441),
    (138.7678, 0.233384, None),
    (-4.1765, 0.219829, 1.6612),
    (-4.13945, 0.1, None),  # 10
    (4.613403, 0.608917, 1.5441),
    (-3.59211, 0.472598, None),
    (-7.00157, 0.32, 1.5441),
    (1.69, 0.110689, None),
    (INF, 0.21, 1.5183),  # 15
    (INF, 0.549988, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12242032B2/table-35")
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
