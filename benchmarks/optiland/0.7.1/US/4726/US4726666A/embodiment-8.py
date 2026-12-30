"""Zoom lens for a 35 mm camera, 7 elements, 42 to 72 mm, f/3.6 to 4.6. Optiland 0.7.1.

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
    1: (28.3, 39.55),
    2: (12.7, 46.63),
    3: (1.0, 55.74),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    11: (11.3884, -1.08283e-05, -1.30588e-06, -1.85365e-07, -6.87096e-09, 2.30748e-09, 5.40297e-10, -3.41406e-11, 3.0109e-12, -1.12265e-12),
    12: (-97.6615, 5.08325e-06, 4.24355e-07, 1.43812e-07, 2.40718e-08, 2.64234e-09, 2.01226e-10, 1.51836e-11, -2.9129e-12, 3.07268e-13),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 1.6, 1.717),  # 1
        (25.633, 4.97, None),
        (30.137, 3.5, 1.71736),
        (62.261, d4, None),
        (27.946, 3.0, 1.60311),  # 5
        (-226.127, 0.2, None),
        (19.624, 3.0, 1.60311),
        (61.307, 3.0, None),
        (762.31, 5.5, 1.80518),
        (15.329, 4.46, None),  # 10
        (31.437, 2.5, 1.6727),
        (-68.352, 0.56, None),
        (-64.657, 1.0, 1.67003),
        (1038.338, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-8")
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
