"""Zoom lens, 10 elements, 36 to 102 mm, f/3.23 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d19
    1: (13.144, 12.969, 4.846534),
    2: (8.223, 3.897, 31.78888),
    3: (0.293, 0.919, 63.56331),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.244601e-06, 1.594573e-07, -1.71558e-09),
    17: (0.0, 2.604209e-05, 1.49654e-07, -1.165835e-11),
    19: (0.0, 4.551905e-07, -8.629262e-09, 2.03512e-11),
}  # fmt: skip


def rows(d4, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-63.377, 1.4, 1.755),  # 1
        (23.404, 1.14, None),
        (25.115, 4.59, 1.64769),
        (1765.771, d4, None),
        (21.326, 3.52, 1.713),  # 5
        (-40.733, 0.7, 1.84666),
        (-70.732, 0.9, None),
        (INF, 0.8, None),
        (17.54, 2.08, 1.56384),
        (65.528, 0.81, None),  # 10
        (-41.12, 3.7, 1.834),
        (15.319, 2.4, None),
        (32.276, 2.56, 1.56384),
        (-21.358, d14, None),
        (-31.459, 4.26, 1.58144),  # 15
        (-15.771, 3.499, None),
        (-12.979, 2.174, 1.8042),
        (77.535, 6.256, 1.69895),
        (-50.846, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5059006A/embodiment-1")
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
