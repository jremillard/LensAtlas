"""Wide-angle lens, 8 elements, 5.095 mm, f/1.490. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0644, 0.0165, 0.0018, -0.0412, 0.0886, -0.0911, 0.053, -0.0179, 0.0033, -0.0003),
    2: (5.7701, -0.0359, 0.0936, -0.1994, 0.2566, -0.2068, 0.1044, -0.0321, 0.0055, -0.0004),
    3: (-4.7434, -0.0502, 0.0968, -0.2123, 0.3323, -0.3304, 0.2072, -0.0791, 0.0168, -0.0015),
    4: (-6.569, -0.0087, -0.0558, 0.2039, -0.3571, 0.3753, -0.2421, 0.0944, -0.0204, 0.0019),
    5: (-9.7869, -0.0454, 0.1549, -0.4689, 0.7798, -0.8209, 0.5452, -0.2206, 0.0496, -0.0047),
    6: (-8.1203, -0.0373, 0.0197, -0.0363, 0.031, -0.0276, 0.0169, -0.0053, 0.0007, 0.0),
    7: (8.0509, -0.1285, 0.1427, -0.3215, 0.4824, -0.4619, 0.2746, -0.0976, 0.019, -0.0016),
    8: (-16.5055, -0.1028, 0.0934, -0.1654, 0.1981, -0.1521, 0.0746, -0.0224, 0.0037, -0.0003),
    9: (-27.6061, -0.0266, 0.0611, -0.0956, 0.0729, -0.0332, 0.0098, -0.0019, 0.0002, 0.0),
    10: (-1.2761, 0.0702, -0.0651, 0.0291, -0.0095, 0.0031, -0.0008, 0.0001, 0.0, 0.0),
    11: (-3.6589, 0.0559, -0.0802, 0.0497, -0.0205, 0.0052, -0.0008, 0.0001, 0.0, 0.0),
    12: (8.3323, -0.0069, 0.0109, -0.0063, 0.0016, -0.0002, 0.0, 0.0, 0.0, 0.0),
    13: (-4.4601, 0.0505, -0.0475, 0.0181, -0.0037, 0.0005, 0.0, 0.0, 0.0, 0.0),
    14: (-47.3, 0.109, -0.1069, 0.0482, -0.0122, 0.0019, -0.0002, 0.0, 0.0, 0.0),
    15: (-99.0, -0.0701, -0.0085, 0.0229, -0.0086, 0.0016, -0.0002, 0.0, 0.0, 0.0),
    16: (-1.3322, -0.134, 0.0521, -0.0127, 0.002, -0.0002, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.31, 0.934, 1.546),  # 1
    (11.502, 0.222, None),
    (17.984, 0.264, 1.677),
    (5.036, 0.272, None),
    (6.587, 0.512, 1.546),  # 5
    (13.743, 0.264, None),
    (9.392, 0.347, 1.677),
    (8.375, 0.407, None),
    (-7.626, 0.6, 1.546),
    (-2.154, 0.062, None),  # 10
    (52.166, 0.394, 1.546),
    (-12.852, 0.06, None),
    (-9.318, 0.435, 1.546),
    (-9.934, 0.368, None),
    (-7.734, 0.309, 1.546),  # 15
    (2.295, 0.187, None),
    (INF, 0.21, 1.518),
    (INF, 0.64, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11340424B2/table-19")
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
