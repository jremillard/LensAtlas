"""Telephoto lens, 4 elements, 9.43 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.46357, 0.00020857, 0.0011176, 0.00018245, -6.2975e-05, -2.2944e-05, 2.2936e-05, 5.7898e-06),
    2: (99.774, -0.0046976, 0.0074432, -0.0025782, 0.00043969, 0.00010989, 0.0, 0.0),
    4: (68.67, -0.0049354, 0.0057389, -0.0033121, 0.00028879, 5.4701e-05, 0.0, 0.0),
    5: (-29.247, 0.02371, 0.0056531, -0.0083346, 0.0021383, -0.00060389, -2.0421e-05, 6.5113e-05),
    6: (-7.4591, -0.09294, 0.020916, 0.0025437, -0.0040562, 0.00072016, -0.00083934, 0.00043033),
    7: (-2.5918, -0.068523, 0.029256, -0.010542, 0.0052417, -0.0015831, -0.00063654, 0.00039285),
    8: (99.774, 0.0046976, -0.0074432, 0.0025782, -0.00043969, -0.00010989, 0.0, 0.0),
    9: (-0.46357, -0.00020857, -0.0011176, -0.00018245, 6.2975e-05, 2.2944e-05, -2.2936e-05, -5.7898e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.403, 0.686, 1.54),  # 1
    (-17.467, 0.101, None),
    (INF, 0.156, None),
    (17.173, 0.624, 1.66),
    (5.06, 0.583, None),  # 5
    (1.922, 0.433, 1.54),
    (1.009, 0.807, None),
    (17.467, 0.686, 1.54),
    (-3.403, 3.992, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 2.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12044824B2/example-6")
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
