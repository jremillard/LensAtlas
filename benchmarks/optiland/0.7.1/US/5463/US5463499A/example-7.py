"""Zoom lens, 5 elements, 39.13 to 87 mm, f/3.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (8.72, 14.13),
    2: (4.15, 32.9),
    3: (1.49, 57.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00033992982, 1.1890545e-06, 4.7529293e-08, -2.5598455e-10),
    2: (0.0, -0.00030307845, 2.9612906e-06, 1.3834532e-08, 0.0),
    3: (0.0, -9.6392728e-05, 1.0985129e-06, -6.0582298e-09, 0.0),
    6: (0.0, 6.3255518e-05, 1.1434083e-08, 4.0663572e-09, 0.0),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-26.434, 2.0, 1.7495),  # 1
        (-34.072, 4.88, None),
        (44.439, 3.5, 1.51633),
        (-10.041, 1.5, 1.80518),
        (-13.138, d5, None),  # 5
        (1280.856, 3.0, 1.58547),
        (-44.442, 4.74, None),
        (-10.845, 1.5, 1.7725),
        (-117.602, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5463499A/example-7")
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
