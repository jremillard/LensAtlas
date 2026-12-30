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

POSITIONS = {  # d4, d9, d17
    1: (0.75, 0.105, 0.0001128061),
    2: (0.616, 0.163, -0.0007552967),
    3: (0.534, 0.202, -0.001324759),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (88.97791, -0.209806, 2.37494, -2.53, 0.313, 0.300233, 2.0802, -0.260599, 0.392813, -6.87878, 1.05687, 14.2571, -34.2406, 51.3254, -27.5356),
    4: (-38.35042, -0.129365, 1.57405, 0.646, -6.46, 5.95628, 3.77463, -2.36875, -5.77412, 7.70609, -30.5282, 29.2867, -32.6734, 123.894, -104.232),
    8: (0.0, 0.0, -0.155721, 0.0, -1.14746, 0.0, 4.76642, 0.0, -37.4955, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.0441173, 0.0, -0.45914, 0.0, -1.6531, 0.0, -11.9278, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-9.112, 0.065, 1.4875),  # 1
        (0.977, 0.203, None),
        (-7.308, 0.157, 1.491),
        (4.723, d4, None),
        (3.085, 0.213, 1.834),  # 5
        (-3.786, 0.68, None),
        (INF, 0.655, None),
        (3.115, 0.269, 1.5686),
        (-1.146, d9, None),
        (-1.331, 0.06, 1.8052),  # 10
        (1.491, 0.479, None),
        (-7.412, 0.314, 1.5891),
        (-1.288, 0.005, None),
        (2.579, 0.338, 1.5891),
        (-2.514, 0.785, None),  # 15
        (INF, 1.271, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-4")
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
