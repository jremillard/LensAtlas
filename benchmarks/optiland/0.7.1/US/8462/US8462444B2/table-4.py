"""Zoom lens, 9 elements, 20.62 to 48.53 mm, f/3.56 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d18
    1: (INF, 17.539, 3.738, 4.486, 18.952),
    2: (INF, 7.58, 4.968, 3.256, 27.625),
    3: (INF, 1.303, 6.574, 1.65, 40.51),
    4: (190.0, 20.49, 3.738, 4.486, 18.952),
    5: (190.0, 10.531, 4.968, 3.256, 27.625),
    6: (190.0, 4.254, 6.574, 1.65, 40.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.83826e-05, 1.99127e-07, 1.60199e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (46.076, 1.2, 1.7433),  # 1
        (13.263, 5.93, None),
        (-52.606, 1.2, 1.65844),
        (106.375, 0.2, None),
        (28.455, 2.37, 1.92286),  # 5
        (64.855, d6, None),
        (21.217, 2.99, 1.48749),
        (-35.555, 0.67, None),
        (INF, 0.51, None),
        (15.964, 3.72, 1.63854),  # 10
        (-113.115, 0.8, 1.84666),
        (26.449, d12, None),
        (-24.295, 1.5, 1.497),
        (114.966, d14, None),
        (27.87, 3.5, 1.51424),  # 15
        (-26.661, 2.27, None),
        (-24.781, 1.1, 1.5168),
        (-183.0, d18, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462444B2/table-4")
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
