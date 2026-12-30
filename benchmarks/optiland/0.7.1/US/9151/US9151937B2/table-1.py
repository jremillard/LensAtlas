"""Microscope objective for a close object, 10 elements, 103.95 mm, magnification 1, NA 0.25. Optiland 0.7.1.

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
    1: (-971.414, 0.000502632, -1.89989e-05, 7.41491e-08),
    2: (-3.546, -0.000117216, -3.40925e-06, -7.1208e-08),
    3: (-0.82, -0.000368418, 1.23021e-06, -1.91476e-07),
    4: (-2.549, -5.11751e-05, 2.59016e-05, -4.23106e-06),
    5: (-41.834, 0.00116926, 4.04202e-05, 5.90751e-07),
    6: (-10.826, 0.00120017, -0.000167324, 1.00681e-05),
    7: (-323.372, -0.00133721, -7.57104e-05, 0.0),
    8: (-56.057, 0.000562466, 2.318e-05, 0.0),
    9: (-8.574, -0.000431572, 7.85879e-06, 0.0),
    10: (-3367.122, -0.00108162, 0.0, 0.0),
    12: (-3367.122, 0.00108162, 0.0, 0.0),
    13: (-8.574, 0.000431572, -7.85879e-06, 0.0),
    14: (-56.057, -0.000562466, -2.318e-05, 0.0),
    15: (-323.372, 0.00133721, 7.57104e-05, 0.0),
    16: (-10.826, -0.00120017, 0.000167324, -1.00681e-05),
    17: (-41.834, -0.00116926, -4.04202e-05, -5.90751e-07),
    18: (-2.549, 5.11751e-05, -2.59016e-05, 4.23106e-06),
    19: (-0.82, 0.000368418, -1.23021e-06, 1.91476e-07),
    20: (-3.546, 0.000117216, 3.40925e-06, 7.1208e-08),
    21: (-971.414, -0.000502632, 1.89989e-05, -7.41491e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (56.907, 2.99, 1.53368),  # 1
    (-4.184, 0.89, None),
    (5.571, 2.08, 1.6349),
    (2.582, 1.78, None),
    (-12.567, 1.55, 1.53368),  # 5
    (-9.471, 0.16, None),
    (-81.714, 1.53, 1.61417),
    (16.993, 1.27, None),
    (10.146, 0.89, 1.53368),
    (2551.254, 0.05, None),  # 10
    (INF, 0.05, None),
    (-2551.254, 0.89, 1.53368),
    (-10.146, 1.27, None),
    (-16.993, 1.53, 1.61417),
    (81.714, 0.16, None),  # 15
    (9.471, 1.55, 1.53368),
    (12.567, 1.78, None),
    (-2.582, 2.08, 1.6349),
    (-5.571, 0.89, None),
    (4.184, 2.99, 1.53368),  # 20
    (-56.907, 10.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151937B2/table-1")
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
