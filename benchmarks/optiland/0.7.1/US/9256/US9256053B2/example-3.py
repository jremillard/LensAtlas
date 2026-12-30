"""Miniature camera lens, 5 elements, 4.212 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.7479079, 0.32599645, -0.20314144, 0.16827661, 0.0039390055, -0.039073175, -0.013573368),
    2: (-11.0, 0.10565895, -0.12898101, 0.1962607, -0.20021348, 0.050960716, 0.072142391),
    3: (9.0, 0.080739503, 0.0056175812, 0.16603389, -0.67511992, 1.1101817, -0.46426637),
    4: (8.9369397, 0.020029302, 0.09638121, 0.031738336, -0.022912745, 0.48862029, 0.039064466),
    6: (-8.1849228, -0.06874559, -0.34130743, 0.91904077, -0.99744367, 0.23107514, 0.0),
    7: (6.6732186, 0.056707326, -0.067285955, 0.14430643, -0.042607641, 0.010424032, 0.0),
    8: (-3.779729, 0.040581377, -0.053370313, -0.17758507, 0.20410163, -0.10597335, 0.017025259),
    9: (-5.0141873, 0.017417825, 0.018553339, -0.079231391, 0.043813715, -0.010977041, 0.00044280873),
    10: (-11.0, -0.001024301, -0.037814154, 0.032220461, -0.011739444, 0.0019022359, -0.00011268871),
    11: (-11.000009, -0.073971505, 0.036781902, -0.015369751, 0.0042119536, -0.0006730963, 4.2571818e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.21939, 0.634, 1.5434),  # 1
    (-16.01034, 0.024, None),
    (-22.66325, 0.2, 1.63551),
    (3.35058, 0.056, None),
    (INF, 0.325, None),  # 5
    (-2.72872, 0.605, 1.63551),
    (-3.12683, 0.472, None),
    (-1.45769, 0.337, 1.5434),
    (-1.29326, 0.735, None),
    (-11.48373, 0.202, 1.5434),  # 10
    (2.2464, 0.5, None),
    (INF, 0.3, 1.5168),
    (INF, 0.016, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9256053B2/example-3")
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
