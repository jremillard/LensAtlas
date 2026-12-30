"""Zoom lens, 8 elements, 4.4 to 12.09 mm, f/3.55 to 6.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (1.08, 5.418, 0.488, 0.497471),
    2: (2.76, 1.345, 2.882, 0.49341),
    3: (1.033, 0.4, 5.553, 0.495004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (0.0, -8.9951111e-05, 1.1825219e-05, -3.9586275e-06, 4.0470829e-07, 0.0, 0.0),
    12: (0.0, -0.036204412, 0.0013425046, 0.00084209913, -4.527829e-06, 0.0, 0.0),
    13: (0.0, -0.028813056, 0.0065696774, -0.0002889768, 0.00047934063, 0.0, 0.0),
    15: (0.0, -0.056638179, 0.0010094347, 0.0021079106, 9.7603176e-05, 0.0, 0.0),
    16: (0.0, -0.039790895, 0.0069130197, -0.00021312615, 4.3475116e-05, 0.0, 0.0),
    17: (0.0, -0.0044005716, 0.0014126293, -1.1386831e-05, -2.1513702e-05, 0.0, 0.0),
    18: (0.0, 0.005227818, 0.0017967416, -0.00018334812, 3.2896371e-05, -6.5852086e-06, 4.0258351e-07),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (20.499, 0.5, 1.883),  # 1
        (7.519, 1.0, None),
        (INF, 4.88, 1.90366),
        (INF, d4, None),
        (-6.388, 0.5, 1.7725),  # 5
        (7.99, 0.01, 1.514),
        (7.99, 1.033, 1.90366),
        (-17.207, d8, None),
        (INF, 0.0, None),
        (2.428, 1.586, 1.497),  # 10
        (-7.354, 0.363, None),
        (-34.785, 0.7, 1.6355),
        (8.201, 0.477, None),
        (INF, 2.668, None),
        (-4.52, 0.7, 1.53048),  # 15
        (19.118, d16, None),
        (-6.659, 1.299, 1.6028),
        (-3.136, 0.2, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529035B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
