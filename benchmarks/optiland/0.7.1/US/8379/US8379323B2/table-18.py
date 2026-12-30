"""Miniature camera lens, 6 elements, 3.87 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.987803, 0.0119189, 0.0132652, -0.0328231, 0.0417952, -0.0296506, 0.00503904, 0.0),
    2: (-1.0, 0.0274759, 0.0399014, -0.0607463, -0.0571466, 0.119766, -0.0498155, 0.0),
    4: (0.721756, -0.0749505, 0.192788, -0.221093, 0.132781, -0.10567, 0.0844218, 0.0),
    5: (-1.0, -0.124508, 0.177816, -0.132836, 0.0195704, 0.0310376, -0.000470223, 0.0),
    6: (-10.0, -0.287843, 0.111349, -0.199612, 0.178799, -0.0251915, 0.000248194, 0.0),
    7: (-1.0, -0.292941, 0.178871, -0.127065, 0.0759034, -0.00942813, -0.00434962, 0.0),
    8: (-1.0, -0.102983, 0.0826696, 0.00512714, -0.0220525, 0.00700717, -0.00041636, 0.0),
    9: (-0.388802, -0.0210863, 0.00125304, 0.00179295, 0.00210788, 0.00116353, 0.0, 0.0),
    10: (2.82999, -0.0231414, -0.00315937, 0.00226706, 0.000510046, 5.10518e-05, -2.56722e-05, 0.0),
    11: (-0.750729, 0.0830318, -0.0296885, 0.0343468, -0.0112163, 0.00120946, -1.43286e-05, 0.0),
    12: (-1.93753, 0.0916109, -0.0376254, 0.00823798, -0.000678276, 4.69908e-05, -6.43029e-06, -8.96491e-07),
    13: (-1.0, 0.0492806, -0.0227772, 0.00268908, 3.71859e-05, -2.87866e-05, -2.00094e-06, 4.41366e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9794, 0.551, 1.54),  # 1
    (-12.6235, 0.035, None),
    (INF, 0.034, None),
    (3.3537, 0.264, 1.633),
    (1.77906, 0.458, None),  # 5
    (9.0909, 0.264, 1.633),
    (3.3338, 0.12, None),
    (88.0532, 0.807, 1.544),
    (-1.96459, 0.2, None),
    (-4.815, 0.5, 1.544),  # 10
    (-1.26194, 0.449, None),
    (-0.84589, 0.365, 1.544),
    (-8.9286, 0.4, None),
    (INF, 0.3, 1.517),
    (INF, 0.286, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8379323B2/table-18")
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
