"""Miniature camera lens, 7 elements, 3.956 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.93283

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.086312, -0.02683, -0.0068997, 0.0062264, 0.0029877, -0.0055316, 0.0020288, 0.0),
    2: (-3.6151, -0.019586, -0.0081655, 0.0075934, 0.004769, -0.0068178, 0.0029259, 0.0),
    3: (-6.1246, -0.016192, -0.021488, -0.022485, -0.00022581, 0.011274, -0.013321, 0.0),
    4: (123.73, -0.071314, -0.013491, -0.0072086, 0.00094814, 0.0003311, -0.0049111, 0.00085662),
    5: (0.0, -0.0059882, 0.0079002, 0.0054456, -0.004887, -0.00028227, 0.00016692, -0.00014331),
    6: (0.0, 0.0031767, 0.012204, 0.0019804, -0.0013409, -0.0027365, 0.0009218, -0.00063108),
    7: (-11.968, -0.11292, -0.014683, -0.011327, 0.0091874, 0.0076493, 0.0013209, -0.0023738),
    8: (8.7903, -0.070619, -0.0058584, 0.00015392, -0.00099094, 5.7745e-05, 0.0, 0.0),
    9: (7.1642, 0.0010697, 0.015933, -0.0087167, -0.00035765, 0.00038531, 0.0, 0.0),
    10: (-2.9427, -0.073186, 0.018094, -0.0019554, 0.00071255, 0.0, 0.0, 0.0),
    11: (26.198, -0.018638, 0.0018851, 7.4067e-05, -4.0033e-05, 0.0, 0.0, 0.0),
    12: (-2.258, -0.0034888, -0.00021361, -2.4128e-05, 1.4691e-07, 0.0, 0.0, 0.0),
    13: (-1.7846, -0.0011752, -0.0002512, -6.4306e-06, 1.953e-06, 0.0, 0.0, 0.0),
    14: (-6.663, -0.010503, 0.0020216, -0.00021041, 7.368e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.3641, 0.18, 1.6713),  # 1
    (4.4299, 0.102, None),
    (3.3229, 0.504, 1.5445),
    (-13.6952, 0.03, None),
    (2.5043, 0.247, 1.6713),  # 5
    (2.6625, 0.513, None),
    (8.5364, 0.408, 1.6713),
    (4.6998, 0.265, None),
    (-12.7713, 1.049, 1.5352),
    (-1.1291, 0.02, None),  # 10
    (16.3576, 0.522, 1.7),
    (3.2599, 0.1, None),
    (3.797, 0.574, 1.5352),
    (1.5245, 1.154, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.286, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488622B2/table-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=37.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
