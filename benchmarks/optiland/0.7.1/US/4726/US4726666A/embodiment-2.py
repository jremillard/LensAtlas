"""Zoom lens, 8 elements, 36.21 to 68.38 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (36.61, 38.641458),
    2: (16.96, 47.300738),
    3: (4.99, 57.259764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (27.5664, -2.97864e-05, 5.19308e-07, 1.00146e-08, 5.50329e-12, 3.81699e-12),
    16: (6.08956, -5.7632e-06, 3.61046e-07, -3.855e-09, 3.49243e-10, -4.24563e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (88.271, 1.4, 1.72342),  # 1
        (23.622, 4.3, None),
        (67.232, 1.4, 1.8061),
        (35.092, 2.4, None),
        (28.985, 3.9, 1.80518),  # 5
        (68.901, d6, None),
        (18.155, 3.9, 1.62299),
        (85.686, 0.2, None),
        (19.335, 3.6, 1.51633),
        (59.14, 0.4, None),  # 10
        (111.728, 4.5, 1.80518),
        (12.753, 1.6, None),
        (16.168, 3.5, 1.72825),
        (37.823, 2.1, None),
        (-39.999, 1.5, 1.492),  # 15
        (-46.267, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-2")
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
