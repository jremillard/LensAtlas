"""Zoom projection lens for a pixel panel, 142.22 to 155.824 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d9, d17, d18
    1: (4205.2, 11.518, 20.76, 48.23, -249.99, 504.035),
    2: (4200.19, 11.518, 11.522, 57.514, -245.654, 504.035),
    3: (4195.98, 11.518, 3.0, 65.983, -241.09, 504.035),
    4: (1594.6, 7.775, 11.522, 57.514, -237.388, 504.035),
    5: (10598.6, 13.252, 11.522, 57.514, -249.113, 504.035),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.228e-07, 3.3804e-11, -6.7708e-16, -4.3472e-19, 4.8435e-23, -1.5927e-27),
    2: (-0.6, -3.1725e-07, 5.6735e-12, -1.3489e-14, 1.0145e-17, -2.6514e-21, 2.0405e-25),
}  # fmt: skip


def rows(d4, d6, d9, d17, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (139.1783, 12.0, 1.49176),  # 1
        (51.288, 224.88409, None),
        (246.8481, 9.0, 1.80518),
        (INF, d4, None),
        (INF, 7.0, 1.834),  # 5
        (252.9223, d6, None),
        (273.0633, 17.0, 1.48749),
        (-114.4438, 7.0, 1.62004),
        (-179.9972, d9, None),
        (103.74, 22.0, 1.48749),  # 10
        (-483.1217, 0.3, None),
        (INF, 9.0, 1.7859),
        (102.3704, 8.6, None),
        (199.2325, 26.5, 1.497),
        (-95.2652, 1.2, None),  # 15
        (-90.2695, 8.5, 1.7859),
        (-207.3439, d17, None),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5900989A/table-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
print(json.dumps(out))
