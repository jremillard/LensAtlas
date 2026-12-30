"""Zoom lens, 9 elements, 20.52 to 48.52 mm, f/3.58 to 5.85. Optiland 0.7.1.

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
    1: (INF, 18.52235, 2.96086, 4.96302, 21.12195),
    2: (INF, 8.07158, 4.31211, 3.61178, 29.78063),
    3: (INF, 1.50189, 6.27206, 1.65182, 42.4551),
    4: (190.0, 21.55631, 2.96086, 4.96302, 21.12195),
    5: (190.0, 11.10554, 4.31211, 3.61178, 29.78063),
    6: (190.0, 4.53584, 6.27206, 1.65182, 42.4551),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.51937e-05, 2.44053e-07, 1.92516e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (43.5, 1.2, 1.7433),  # 1
        (13.189, 5.92, None),
        (-52.932, 1.2, 1.65844),
        (100.0, 0.22, None),
        (28.26, 2.36, 1.92286),  # 5
        (64.817, d6, None),
        (23.094, 2.55, 1.48749),
        (-31.89, 0.51, None),
        (INF, 0.51, None),
        (15.386, 3.72, 1.63854),  # 10
        (-183.0, 1.2, 1.84666),
        (23.717, d12, None),
        (-26.0, 0.94, 1.497),
        (106.9, d14, None),
        (34.0, 3.5, 1.51424),  # 15
        (-24.9, 1.17, None),
        (-27.827, 1.1, 1.5168),
        (-183.0, d18, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462444B2/table-1")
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
