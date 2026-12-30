"""Zoom lens, 12 elements, 33 to 43 mm, f/2.92 to 3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d10, d15, d21, d29
    1: (13.0, 5.0, 25.0, 19.1, 12.5, 0.538),
    2: (13.493, 14.338, 15.168, 24.6, 7.0, 0.538),
    3: (17.44, 20.577, 4.983, 30.1, 1.5, 0.538),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0, 2.4917e-06, 2.0214e-10, 1.0558e-12),
    13: (0.0, -9.703e-07, -2.1292e-09, -1.4844e-12),
}  # fmt: skip


def rows(d4, d8, d10, d15, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (44.752, 4.0, 1.5251),  # 1
        (31.565, 5.8, None),
        (110.847, 2.3, 1.48749),
        (31.316, d4, None),
        (-39.478, 1.8, 1.71736),  # 5
        (163.977, 1.8, None),
        (153.34, 7.5, 1.7725),
        (-44.714, d8, None),
        (62.107, 5.2, 1.805),
        (-931.541, d10, None),  # 10
        (66.136, 1.4, 1.62041),
        (22.13, 2.1, None),
        (23.718, 2.8, 1.80518),
        (33.672, 2.2, None),
        (INF, d15, None),  # 15
        (-105.66, 6.7, 1.497),
        (-28.799, 1.2, None),
        (-30.626, 1.9, 1.71736),
        (166.242, 3.0, None),
        (-212.494, 7.0, 1.497),  # 20
        (-37.942, d21, None),
        (151.852, 6.0, 1.497),
        (-65.922, 0.2, None),
        (58.021, 5.0, 1.497),
        (817.027, 25.7, None),  # 25
        (INF, 32.5, 1.5168),
        (INF, 4.0, None),
        (INF, 3.0, 1.50847),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785055B2/example-8")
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
print(json.dumps(out))
