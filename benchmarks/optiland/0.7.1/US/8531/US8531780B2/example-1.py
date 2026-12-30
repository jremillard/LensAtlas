"""Miniature camera lens, 4 elements, 4.28 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.43102, 0.0174779, -0.00302481, 0.000181707, -4.60041e-06, 3.81796e-09, 0.0, 0.0),
    2: (-1.09749, 0.0295326, 0.000368437, -0.00214703, 0.000686435, -0.000119256, 7.34067e-06, 0.0),
    3: (-1.25703, 0.012017, 0.00200949, -0.000575803, 0.000987197, -0.000672827, 0.00024422, -3.06762e-05),
    4: (-0.392373, 0.00481412, 0.00497586, -0.00295555, 0.00115838, -5.32378e-05, -6.5362e-05, 1.09514e-05),
    6: (-1.0, -0.156046, 0.105709, -0.0501661, 0.0187024, -0.00997343, 0.00466106, -0.000938111),
    7: (-9.8442, -0.0741998, 0.0419767, -0.00134813, -0.00593645, 0.00202829, -3.64834e-05, -7.14048e-05),
    8: (-1.0, -0.00583217, -0.0148447, 0.0212493, -0.00611528, -0.000705078, 0.000649436, -9.96671e-05),
    9: (-0.745177, 0.0146532, 0.00624519, -0.00511967, 0.00465652, -0.00206127, 0.000475093, -4.91615e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.1637, 0.992, 1.53),  # 1
    (1.13075, 4.145, None),
    (2.66454, 1.005, 1.53),
    (-6.7714, 0.093, None),
    (INF, 0.782, None),  # 5
    (17.4718, 0.317, 1.632),
    (2.2027, 0.16, None),
    (8.2792, 0.807, 1.53),
    (-3.0133, 3.0, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.5, None),
    (INF, 0.4, 1.517),
    (INF, 0.603, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8531780B2/example-1")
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
