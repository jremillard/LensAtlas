"""Zoom lens, 10 elements, 46.144 to 77.2 mm, f/4 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d14, d20
    1: (INF, 5.54, 1.2, 13.04, 19.54),
    2: (INF, 5.54, 1.2, 8.8, 30.47),
    3: (INF, 5.54, 1.2, 2.04, 59.35),
    4: (2359.5, 5.04, 1.7, 13.04, 19.54),
    5: (2352.9, 5.04, 1.7, 8.8, 30.47),
    6: (2330.8, 5.03, 1.71, 2.04, 59.35),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.163e-07, 2.208e-09, 0.0),
    13: (0.0, 1.502e-05, 3.162e-08, 3.123e-11),
}  # fmt: skip


def rows(d6, d13, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (71.825, 2.0, 1.6784),  # 1
        (19.283, 6.62, None),
        (196.788, 2.6, 1.49),
        (-196.815, 1.97, None),
        (52.878, 2.83, 1.6777),  # 5
        (97.227, d6, None),
        (19.676, 3.2, 1.65378),
        (25.469, 10.65, None),
        (32.288, 3.41, 1.51633),
        (-33.824, 1.4, 1.80518),  # 10
        (406.932, 1.25, None),
        (-230.79, 2.2, 1.73077),
        (-30.094, d13, None),
        (INF, d14, None),
        (-97.941, 3.7, 1.6),  # 15
        (-24.633, 1.08, None),
        (-39.228, 1.6, 1.78),
        (-99.335, 4.65, None),
        (-18.837, 2.0, 1.7725),
        (-90.523, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6178050B1/embodiment-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
