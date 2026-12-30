"""Zoom lens, 14 elements, 16.3 to 43.7 mm, f/3.2 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.81  # no value depends on it

POSITIONS = {  # d8, d15, d18, d24
    1: (52.33, 2.14, 15.4, 38.14),
    2: (30.74, 5.31, 12.23, 43.21),
    3: (14.81, 10.17, 7.37, 50.06),
    4: (4.9, 15.24, 2.3, 59.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -1.8163e-05, -1.3623e-09, -5.5096e-11),
    19: (-1.0, -1.0883e-05, 2.9355e-09, 0.0),
}  # fmt: skip


def rows(d8, d15, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (35.0, 1.6, 1.7725),  # 1
        (18.043, 11.17, None),
        (626.03, 1.5, 1.713),
        (27.506, 3.93, None),
        (47.906, 2.2, 1.52538),  # 5
        (37.86, 5.69, None),
        (142.427, 2.99, 1.80518),
        (-164.92, d8, None),
        (388.486, 1.48, 1.58913),
        (-328.902, 0.2, None),  # 10
        (83.05, 2.97, 1.48749),
        (-57.083, 0.5, None),
        (34.155, 5.29, 1.48749),
        (-28.116, 1.3, 1.6668),
        (-112.249, d15, None),  # 15
        (-77.431, 2.69, 1.80518),
        (-20.892, 1.2, 1.762),
        (81.895, d18, None),
        (313.107, 0.1, 1.52972),
        (313.107, 4.76, 1.58913),  # 20
        (-31.16, 0.1, None),
        (124.786, 1.3, 1.8061),
        (18.222, 5.26, 1.48749),
        (-144.055, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106520B2/embodiment-9")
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
