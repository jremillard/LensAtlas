"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d7, d9, d16
    1: (0.724, 1.3, 0.121, 0.0001188575),
    2: (0.643, 1.241, 0.261, -0.0007309779),
    3: (0.596, 1.199, 0.351, -0.001739086),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-39.21328, -0.190445, 1.62889, -1.88322, 0.697657, -0.0659503, 1.2794, -0.848508, 0.925333, -4.99688, 3.10456, 14.2847, -39.3276, 44.3108, -18.6021),
    2: (-12.0767, -0.151977, 1.70461, 0.158531, -6.26103, 6.47516, 4.31983, -2.1889, -6.79561, 5.04435, -33.4479, 31.479, -19.9656, 142.427, -138.46),
    8: (0.0, 0.0, -0.13442, 0.0, -0.743531, 0.0, 1.67462, 0.0, -10.4339, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.0510908, 0.0, -0.38632, 0.0, 0.113523, 0.0, -4.13321, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d7, d9, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-2.128, 0.208, 1.491),  # 1
        (-4.022, 0.318, None),
        (-1.922, 0.063, 1.4875),
        (0.906, d4, None),
        (2.824, 0.181, 1.804),  # 5
        (-2.858, 0.262, None),
        (INF, d7, None),
        (-4.797, 0.262, 1.5686),
        (-1.108, d9, None),
        (-1.477, 0.059, 1.7552),  # 10
        (1.425, 0.315, 1.5163),
        (-1.379, 0.304, None),
        (1.731, 0.28, 1.7205),
        (-32.455, 0.659, None),
        (INF, 1.271, 1.5163),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-12")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
