"""Zoom lens, 14 elements, 16.3 to 43.7 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d15, d18, d24
    1: (54.81, 2.66, 15.4, 37.22),
    2: (32.14, 5.71, 12.34, 41.85),
    3: (15.38, 10.5, 7.55, 47.89),
    4: (5.01, 15.76, 2.3, 55.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -1.771e-05, -4.591e-09, -5.69e-11),
    19: (-1.0, -1.193e-05, 2.91e-09, 0.0),
}  # fmt: skip


def rows(d8, d15, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (61.5, 1.6, 1.6968),  # 1
        (18.346, 8.79, None),
        (89.373, 1.5, 1.713),
        (29.259, 4.67, None),
        (58.477, 2.2, 1.52538),  # 5
        (44.918, 4.98, None),
        (1012.5, 2.6, 1.84666),
        (-108.664, d8, None),
        (104.8, 2.1, 1.48749),
        (-508.34, 0.2, None),  # 10
        (63.95, 3.7, 1.497),
        (-63.95, 0.52, None),
        (40.113, 5.94, 1.48749),
        (-28.179, 1.3, 1.6727),
        (-108.316, d15, None),  # 15
        (-58.917, 3.23, 1.80518),
        (-16.614, 1.2, 1.762),
        (75.438, d18, None),
        (278.456, 0.1, 1.52972),
        (280.0, 4.76, 1.58913),  # 20
        (-30.938, 0.1, None),
        (575.504, 1.3, 1.8061),
        (20.24, 5.71, 1.48749),
        (-58.125, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106520B2/embodiment-8")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
