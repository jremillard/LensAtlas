"""Projection lens with an image inside, 21 elements, 1 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 33
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-5.39711147, 0.000916864511, 0.00289267772, -0.000857307839, 0.000115264488, 2.99723532e-06, -2.93892374e-06, 1.89600851e-07, 3.44500426e-08, -4.4336097e-09, -1.12309223e-10, 3.68181577e-11, -7.5632237e-13, -1.07547454e-13, 4.58085614e-15),
    2: (-16.0, 0.0148771351, -0.0211071797, 0.0215663281, -0.0153387516, 0.0076326341, -0.00269579949, 0.000689533898, -0.000129321776, 1.78022732e-05, -1.77775823e-06, 1.25235136e-07, -5.89622716e-09, 1.663979e-10, -2.12773172e-12),
    9: (0.0, 0.0, 0.00600058789, 0.000530088598, -0.000724081696, 9.19747598e-05, -2.33271162e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, 0.00592633033, -0.000249331153, -0.000374512253, 1.37538719e-05, 6.96954755e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (-3.43915809, -0.014798734, 0.0215652811, -0.00298423037, -0.00912331226, 0.00779897004, -0.00281417434, 0.000417091589, 2.17570413e-05, -1.1941823e-05, -1.00462643e-06, 7.70262851e-07, -1.17430488e-07, 8.10744381e-09, -2.47060724e-10),
    22: (-2.109131, -0.0173680892, 0.0301885404, -0.0120836426, 0.00215123108, 7.55845488e-05, 2.64939899e-05, -5.56610656e-05, 8.9387883e-06, 1.49549569e-06, -2.4840189e-07, -6.48408467e-08, 5.02009387e-09, 2.32563982e-09, -2.5401706e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.0518, 0.7831, 1.53158),  # 1
    (53.4324, 1.1069, None),
    (12.6834, 0.5338, 1.8061),
    (6.2958, 1.7177, None),
    (12.6433, 0.3952, 1.90366),  # 5
    (4.6057, 2.7478, None),
    (-14.5435, 0.2952, 1.6779),
    (6.9377, 0.4782, None),
    (10.8264, 0.744, 1.491),
    (7.9159, 7.9154, None),  # 10
    (-59.819, 0.8796, 1.7495),
    (-11.3463, 0.0059, None),
    (14.6852, 0.8649, 1.5927),
    (3713.1129, 8.2657, None),
    (12.1496, 1.8251, 1.437),  # 15
    (-13.3582, 0.0057, None),
    (21.0529, 1.8939, 1.58913),
    (-7.6748, 0.3216, 1.80518),
    (4.9616, 3.2363, 1.497),
    (-14.2869, 5.453, None),  # 20
    (-5.1198, 0.7831, 1.491),
    (-3.9989, 0.0588, None),
    (16.5109, 0.9123, 1.80518),
    (-438.7278, 9.1534, None),
    (-42.0849, 1.3042, 1.80518),  # 25
    (-12.0276, 17.981, None),
    (69.118, 0.3194, 1.8061),
    (14.8391, 0.8354, None),
    (-21.7078, 0.6251, 1.834),
    (-11.2383, 0.0061, None),  # 30
    (8.9655, 1.4198, 1.59282),
    (-48.8451, 5.8986, None),
    (INF, 3.2114, None),
    (-5.8492, 0.2107, 1.76182),
    (5.6919, 1.274, 1.497),  # 35
    (-7.2868, 0.006, None),
    (16.8975, 0.7524, 1.497),
    (-15.1218, 2.9368, None),
    (348.0084, 1.0801, 1.89286),
    (-8.9629, 3.524, None),  # 40
    (INF, 4.8944, 1.51633),
    (INF, 0.0035, None),  # 42
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10451854B2/example-3")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
