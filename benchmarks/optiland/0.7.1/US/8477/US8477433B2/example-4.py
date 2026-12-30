"""Miniature camera lens, 4 elements, 3.83 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.31887, 0.0527913, -0.259452, 1.17697, -2.83482, 3.55878, -2.46838, 0.696371, 0.0, 0.0),
    3: (-76.3063, 0.00404736, -0.24475, 1.04745, -2.7891, 3.79706, -2.84004, 0.698691, 0.0, 0.0),
    4: (50.7128, 0.14496, -0.516446, 1.72345, -3.51416, 3.97676, -2.60283, 0.874495, 0.0, 0.0),
    5: (-2.87342, 0.160686, -0.739861, 2.68256, -5.57592, 6.50857, -3.91695, 0.965771, 0.0, 0.0),
    6: (90.0, -0.0732394, 0.195516, -0.435508, 0.513482, -0.353033, 0.130791, -0.0211861, 0.0, 0.0),
    7: (-3.51112, -0.277354, 0.742151, -1.12902, 0.958337, -0.457386, 0.114987, -0.0117858, 0.0, 0.0),
    8: (-2.71433, -0.731824, 1.76336, -2.75621, 2.67601, -1.6299, 0.625357, -0.146667, 0.0191975, -0.00107478),
    9: (-20.566, 0.011437, -0.148132, 0.171865, -0.11051, 0.0442576, -0.0112521, 0.00176018, -0.000154342, 5.80638e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.095, None),  # 1
    (1.71609, 0.693, 1.514),
    (-5.647, 0.077, None),
    (-6.9097, 0.25, 1.614),
    (5.6603, 1.014, None),  # 5
    (22.2051, 0.958, 1.53),
    (-1.33162, 0.296, None),
    (-2.79984, 0.294, 1.514),
    (1.471, 0.4, None),
    (INF, 0.3, 1.516),  # 10
    (INF, 0.299, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477433B2/example-4")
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
