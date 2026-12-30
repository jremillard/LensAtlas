"""Zoom lens, 16 elements, 27.656 to 82.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d14, d21, d28
    1: (INF, 54.125, 10.017, 3.609, 17.467, 38.579),
    2: (INF, 18.73, 10.017, 15.792, 10.521, 47.951),
    3: (INF, 1.278, 10.017, 37.934, 2.699, 57.261),
    4: (395.278, 59.102, 5.039, 3.609, 17.467, 38.57874),
    5: (416.064, 24.513, 4.235, 15.792, 10.521, 47.94842),
    6: (409.886, 8.259, 3.036, 37.934, 2.699, 57.25557),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.927, -4.479e-07, -5.8276e-10, 6.0545e-13, -2.6103e-16),
    18: (10.1165, -3.2602e-06, 2.0017e-08, -8.6879e-11, 2.0447e-13),
}  # fmt: skip


def rows(d6, d10, d14, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (68.649, 2.3, 1.603),  # 1
        (42.005, 12.0, None),
        (-200.063, 2.0, 1.6516),
        (39.669, 1.7, None),
        (56.552, 4.4, 1.86074),  # 5
        (80.192, d6, None),
        (74.866, 1.6, 1.86074),
        (42.253, 8.6, 1.5168),
        (-111.649, 1.6, 1.80458),
        (-125.706, d10, None),  # 10
        (63.859, 6.0, 1.62041),
        (-143.764, 0.1, None),
        (48.361, 4.0, 1.6968),
        (63.052, d14, None),
        (INF, 2.8, None),  # 15
        (-80.845, 2.2, 1.90265),
        (140.24, 1.4, 1.5168),
        (83.911, 2.5, None),
        (-73.986, 1.4, 1.49782),
        (31.399, 3.5, 1.80458),  # 20
        (-1240.249, d21, None),
        (138.989, 1.4, 1.86074),
        (33.034, 7.3, 1.49782),
        (-42.064, 0.1, None),
        (55.077, 7.0, 1.67025),  # 25
        (-116.05, 5.2, None),
        (-48.854, 2.0, 1.80454),
        (-180.965, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774267A/embodiment-5")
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
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
