"""Zoom lens, 7 elements, 26.779 to 95 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d16
    1: (INF, 55.01104, 0.17127, 48.30112),
    2: (INF, 22.42483, 7.73127, 59.64112),
    3: (INF, 1.10904, 23.93127, 83.94112),
    4: (821.9663, 57.8846, 0.17127, 48.30112),
    5: (1451.967, 24.09149, 7.73127, 59.64113),
    6: (2801.994, 1.98622, 23.93127, 83.94114),
    7: (340.5122, 61.44527, 0.17127, 48.30113),
    8: (354.4208, 28.6367, 7.73127, 59.64115),
    9: (334.9202, 7.63723, 23.93127, 83.94123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2889, -2.6622e-06, -9.7533e-10, -3.7704e-12, -4.2736e-15),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (130.8173, 2.0, 1.796681),  # 1
        (25.2797, 6.0, None),
        (50.2674, 2.0, 1.796681),
        (29.6283, 6.2, None),
        (36.3441, 5.0, 1.805182),  # 5
        (89.3067, d6, None),
        (46.982, 3.2, 1.518601),
        (-248.0916, 0.1, None),
        (22.6327, 6.0, 1.518601),
        (-3792.613, 2.0, None),  # 10
        (INF, 2.0, None),
        (-81.59, 8.7, 1.79504),
        (20.174, 1.4, None),
        (41.251, 5.0, 1.625882),
        (-44.4464, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6487024B2/example-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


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
out["m_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
out["m_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
out["m_6"] = magnification(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
out["m_7"] = magnification(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
out["m_8"] = magnification(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_9"] = focus(lens)
out["m_9"] = magnification(lens)
print(json.dumps(out))
