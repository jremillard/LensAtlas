"""Lens with several focus positions, 10 elements, 35 to 32.24 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d7, d10, d18
    1: (INF, 8.398, 6.626, 57.99956),
    2: (310.3378, 10.983, 4.041, 57.99958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.738e-07, -4.28e-09, -5.584e-12),
    18: (0.0, 5.442e-06, 4.855e-09, 7.14e-11),
}  # fmt: skip


def rows(d7, d10, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (47.53, 2.4, 1.7725),  # 1
        (24.551, 10.724, None),
        (163.125, 2.4, 1.804),
        (27.442, 0.2, 1.53256),
        (22.55, 13.368, None),  # 5
        (88.687, 3.488, 1.84666),
        (352.28, d7, None),
        (41.972, 12.623, 1.53202),
        (-50.488, 3.0, 1.8061),
        (-61.672, d10, None),  # 10
        (INF, 1.7, None),
        (35.629, 5.722, 1.48749),
        (-36.978, 1.5, 1.80147),
        (1894.821, 12.172, None),
        (108.674, 3.0, 1.80518),  # 15
        (36.129, 1.08, None),
        (91.811, 3.599, 1.58636),
        (-45.628, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545824B2/example-1")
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
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
