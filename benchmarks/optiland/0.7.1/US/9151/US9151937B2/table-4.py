"""Microscope objective for a close object, 11 elements, 60.48 mm, magnification 1, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 10.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-8136.47, 0.000571134, -2.00614e-05, 0.0),
    2: (-3.272, 9.59493e-05, -1.26826e-05, 0.0),
    3: (-1.068, -0.000523801, 0.0, 0.0),
    4: (-2.482, -0.00087447, 0.0, 0.0),
    5: (-40.369, 0.00014242, -3.86408e-05, 7.11239e-06),
    6: (-10.478, 0.00117511, -0.000278573, 1.44945e-05),
    7: (-29.482, -0.00147024, -9.2588e-05, 0.0),
    8: (-73.068, 0.000228159, 2.12332e-05, 0.0),
    9: (-8.721, -0.000304856, 1.03002e-05, 0.0),
    10: (-9998.897, -0.000987805, 0.0, 0.0),
    12: (-9998.897, 0.000987805, 0.0, 0.0),
    13: (-8.721, 0.000304856, -1.03002e-05, 0.0),
    14: (-73.068, -0.000228159, -2.12332e-05, 0.0),
    15: (-29.482, 0.00147024, 9.2588e-05, 0.0),
    16: (-10.478, -0.00117511, 0.000278573, -1.44945e-05),
    17: (-40.369, -0.00014242, 3.86408e-05, -7.11239e-06),
    18: (-2.482, 0.000847704, -1.73683e-05, 0.0),
    19: (-1.007, 0.0016179, -3.90652e-05, 0.0),
    20: (-5.877, 0.000779125, -1.32507e-05, 0.0),
    21: (-1.068, 0.00057993, 8.86427e-07, 0.0),
    22: (-3.272, -9.59493e-05, 1.26826e-05, 0.0),
    23: (-8136.47, -0.000571134, 2.00614e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (118.59, 3.22, 1.53368),  # 1
    (-4.253, 1.22, None),
    (5.65, 2.03, 1.6349),
    (2.592, 2.12, None),
    (-12.289, 1.26, 1.53368),  # 5
    (-10.692, 0.42, None),
    (2017.727, 0.75, 1.61417),
    (18.173, 0.91, None),
    (9.307, 1.21, 1.53368),
    (-1637.972, 0.05, None),  # 10
    (INF, 0.05, None),
    (1637.972, 1.21, 1.53368),
    (-9.307, 0.91, None),
    (-18.173, 0.75, 1.61417),
    (-2017.727, 0.42, None),  # 15
    (10.692, 1.26, 1.53368),
    (12.289, 2.12, None),
    (-2.552, 1.28, 1.6349),
    (-4.995, 0.2, None),
    (-8.574, 1.73, 1.61417),  # 20
    (-10.336, 0.27, None),
    (4.253, 3.22, 1.53368),
    (-118.59, 10.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151937B2/table-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
