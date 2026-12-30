"""Zoom lens, 16 elements, 27.483 to 77.5 mm, f/2.9. Optiland 0.7.1.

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
    1: (INF, 53.142, 7.063, 1.532, 16.889, 39.683),
    2: (INF, 25.814, 7.063, 9.677, 12.505, 45.49),
    3: (INF, 2.19, 7.063, 30.192, 4.087, 58.82),
    4: (401.441, 57.842, 2.363, 1.532, 16.889, 39.68165),
    5: (419.214, 30.684, 2.179, 9.677, 12.505, 45.48862),
    6: (417.398, 8.058, 1.195, 30.192, 4.087, 58.81693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0842, -4.479e-07, -5.6956e-10, 7.9321e-13, -2.6103e-16),
    18: (-4.946, -3.2602e-06, 1.121e-08, -8.6879e-11, 2.0447e-13),
}  # fmt: skip


def rows(d6, d10, d14, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (72.747, 2.3, 1.603),  # 1
        (37.0, 13.0, None),
        (-172.809, 2.1, 1.58913),
        (39.894, 1.0, None),
        (49.82, 4.4, 1.86074),  # 5
        (74.75, d6, None),
        (63.402, 1.6, 1.86074),
        (37.53, 8.6, 1.5168),
        (-75.887, 1.6, 1.80458),
        (-97.792, d10, None),  # 10
        (96.034, 3.6, 1.62041),
        (261.743, 0.1, None),
        (54.262, 6.0, 1.6968),
        (-5995.277, d14, None),
        (INF, 2.8, None),  # 15
        (-74.414, 2.2, 1.90265),
        (-62.929, 1.45, 1.5168),
        (121.38, 2.5, None),
        (-85.723, 1.4, 1.49782),
        (31.093, 2.6, 1.80458),  # 20
        (84.7589, d21, None),
        (459.69, 1.4, 1.86074),
        (40.24, 7.3, 1.49782),
        (-49.771, 0.1, None),
        (62.369, 7.0, 1.67025),  # 25
        (-76.454, 5.2, None),
        (-32.524, 2.0, 1.80454),
        (-50.194, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774267A/embodiment-3")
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
