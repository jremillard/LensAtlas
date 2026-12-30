"""Zoom lens, 12 elements, 17.34 to 34 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.87  # no value depends on it

POSITIONS = {  # object distance, d9, d12, d21
    1: (INF, 28.2173, 4.66091, 38.05589),
    2: (INF, 12.64142, 4.66091, 46.2328),
    3: (INF, 0.90665, 4.66091, 57.55468),
    4: (214.6659, 31.86189, 1.01632, 38.05589),
    5: (222.065, 16.13954, 1.16279, 46.2328),
    6: (222.4779, 4.53625, 1.03131, 57.55468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (3.9067, 6.7327e-06, 5.3559e-09, 1.0649e-11, 3.9282e-14),
}  # fmt: skip


def rows(d9, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (50.8043, 2.5, 1.796681),  # 1
        (20.5967, 6.3, None),
        (44.5105, 0.1, 1.49521),
        (29.6, 2.0, 1.796681),
        (22.7782, 8.1, None),  # 5
        (-139.6787, 1.7, 1.744),
        (39.1541, 7.6, None),
        (55.9871, 4.8, 1.79504),
        (-162.7617, d9, None),
        (51.5917, 1.0, 1.796681),  # 10
        (22.0212, 3.8, 1.51454),
        (-54.5308, d12, None),
        (INF, 1.0, None),
        (17.9342, 15.0, 1.51823),
        (-23.2318, 1.3, 1.744),  # 15
        (31.1387, 0.7, None),
        (110.7867, 1.3, 1.834),
        (14.8278, 5.3, 1.49782),
        (-20.6243, 0.1, None),
        (106.7115, 1.8, 1.53996),  # 20
        (-746.1291, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6441967B2/example-4")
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
