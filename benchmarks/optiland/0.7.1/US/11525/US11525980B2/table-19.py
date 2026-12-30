"""Wide-angle lens, 5 elements, 2.15 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-11.4502, 0.0010937, -1.9605e-05, 2.4717e-07, -2.001e-09, 9.1486e-12, -1.6507e-14, 0.0),
    2: (87.8544, 0.008224, -0.001099, 0.00011878, -7.1968e-06, 2.3973e-07, -3.2605e-09, 0.0),
    3: (-13.7954, 0.006597, -0.00020558, 2.5133e-06, -2.7821e-07, 8.2506e-09, -6.4665e-11, 0.0),
    4: (47.0075, 0.016652, 0.0017172, -0.00082107, 0.00030038, -5.8674e-05, 6.6169e-06, -3.1001e-07),
    6: (7.1912, -0.0034507, -0.00081395, 0.00043947, -0.00027718, 8.3335e-05, -1.3157e-05, 8.0987e-07),
    7: (0.6228, -0.00043996, 4.3268e-05, -4.059e-05, 7.9452e-06, -8.4803e-07, 2.3037e-08, 9.5226e-10),
    10: (-36.6214, -0.0033115, 0.00014211, -0.00022087, 5.918e-05, -9.2725e-06, 7.5441e-07, -2.6198e-08),
    11: (-51.9719, -0.0014974, -0.00053869, 7.6416e-05, -1.3185e-05, 1.3096e-06, -6.4807e-08, 1.273e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.7253, 1.2, 1.53),  # 1
    (INF, 2.4637, None),
    (-8.0825, 1.2028, 1.53),
    (18.6855, 2.3718, None),
    (INF, 0.3681, None),  # 5
    (-10.1466, 1.8783, 1.62),
    (-4.01, 0.848, None),
    (8.4132, 2.5813, 1.64),
    (-7.8237, 1.6924, None),
    (14.4136, 2.9334, 1.62),  # 10
    (74.8651, 0.2732, None),
    (INF, 0.55, 1.52),
    (INF, 0.0507, None),
    (INF, 0.5, 1.52),
    (INF, 0.451474, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11525980B2/table-19")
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
