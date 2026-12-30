"""Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.7 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d17
    1: (INF, 17.04112, 3.66129, 1.5),
    2: (INF, 7.81817, 2.98472, 6.20412),
    3: (INF, 2.08524, 3.33348, 14.7594),
    4: (100.0, 17.04112, 3.36262, 1.79867),
    5: (100.0, 7.81817, 2.40452, 6.78432),
    6: (100.0, 2.08524, 1.5, 16.59288),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00094576, 2.89e-05, -3.617e-06),
    14: (0.0, -0.00085497, 6.5751e-06, -1.9103e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (21.888, 2.0, 1.80518),  # 1
        (-232.1113, 0.1, None),
        (66.0797, 1.0, 1.72916),
        (3.896, 2.9328, None),
        (102.4655, 1.5, 1.6935),  # 5
        (101.179, d6, None),
        (INF, 1.0, None),
        (10.5283, 2.0, 1.58913),
        (-21.7004, 0.1, None),
        (6.4212, 2.563, 1.58913),  # 10
        (9.0162, 1.4081, None),
        (-21.3483, 1.0, 1.80518),
        (8.9634, 0.6094, None),
        (22.471, 1.6, 1.8061),
        (-55.2464, d15, None),  # 15
        (13.0983, 2.0, 1.48749),
        (-21.7808, d17, None),
        (INF, 1.9, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),  # 20
        (INF, 1.15, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-4")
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
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
