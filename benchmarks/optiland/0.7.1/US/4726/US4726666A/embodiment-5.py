"""Zoom lens for a 35 mm camera, 7 elements, 41.56 to 71 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14
    1: (27.1, 39.89),
    2: (12.7, 46.63),
    3: (1.0, 55.99),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (-50.3475, -3.35976e-05, 1.39115e-06, 3.54187e-07, 1.51775e-08, -3.00018e-09, -7.35689e-10, -8.81076e-11, 4.96835e-12, 1.03e-12),
    14: (-321.565, 3.77064e-05, 1.8847e-06, -1.51047e-07, -2.8071e-08, -1.84619e-09, -1.63467e-11, 6.37356e-12, -2.69814e-12, 4.22031e-13),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (1976.553, 1.6, 1.717),  # 1
        (24.44, 5.01, None),
        (28.903, 3.5, 1.71736),
        (59.106, d4, None),
        (27.119, 3.0, 1.60311),  # 5
        (-235.468, 0.2, None),
        (21.552, 3.0, 1.60311),
        (80.994, 3.0, None),
        (-355.423, 6.52, 1.80518),
        (15.666, 3.23, None),  # 10
        (31.075, 2.5, 1.6727),
        (-52.591, 0.46, None),
        (-33.592, 1.0, 1.67003),
        (-74.622, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
