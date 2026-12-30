"""Zoom lens, 7 elements, 4.39 to 13.28 mm, f/2.7 to 4.1. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d14, d16
    1: (INF, 17.09115, 4.72311, 1.5),
    2: (INF, 7.30302, 3.8053, 6.53742),
    3: (INF, 1.4, 3.35776, 15.30673),
    4: (100.0, 17.09115, 4.41989, 1.80322),
    5: (100.0, 7.30302, 3.23129, 7.11143),
    6: (100.0, 1.4, 1.5, 17.16449),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.00061115, 6.3032e-07, 1.3229e-06),
    14: (0.0, 0.00098979, 1.9313e-05, 4.2402e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (31.2493, 1.95, 1.84666),  # 1
        (-65.0991, 0.6808, None),
        (-444.0763, 1.0, 1.7725),
        (3.9935, 3.8998, None),
        (-137.8476, 1.8521, 1.8061),  # 5
        (-51.1701, d6, None),
        (INF, 1.0, None),
        (7.7924, 2.2, 1.58913),
        (-22.141, 0.1, None),
        (7.3555, 2.9, 1.51633),  # 10
        (-7.3364, 1.0, 1.834),
        (7.7514, 0.9, None),
        (INF, 1.2, 1.58913),
        (-589.1299, d14, None),
        (15.6009, 2.0, 1.48749),  # 15
        (-17.1493, d16, None),
        (INF, 1.9, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.15, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-3")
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
