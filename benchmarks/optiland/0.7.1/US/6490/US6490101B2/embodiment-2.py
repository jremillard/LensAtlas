"""Lens with several focus positions, 11 elements, 36 to 37.11 mm, f/3.6 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d20
    1: (INF, 11.587, 57.80018),
    2: (1436.048, 10.619, 58.76861),
    3: (178.3212, 3.613, 65.77411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 2.629e-06, -6.085e-09, -5.376e-12, -1.712e-14),
    20: (0.0, 7.477e-06, 8.373e-09, 2.271e-11, 0.0),
}  # fmt: skip


def rows(d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (55.872, 2.2, 1.7725),  # 1
        (22.752, 9.124, None),
        (49.667, 2.0, 1.72916),
        (24.42, 0.4, 1.527),
        (20.123, 12.359, None),  # 5
        (55.753, 5.617, 1.7552),
        (-451.787, 1.938, None),
        (-109.206, 9.637, 1.51454),
        (-23.786, 1.529, 1.804),
        (-288.733, 0.612, None),  # 10
        (-219.543, 8.696, 1.51823),
        (-29.006, d12, None),
        (36.089, 7.0, 1.48749),
        (-61.299, 1.5, 1.84666),
        (-129.668, 8.939, None),  # 15
        (INF, 13.27, None),
        (209.027, 1.3, 1.80518),
        (55.163, 0.571, None),
        (115.405, 2.92, 1.58636),
        (-88.669, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6490101B2/embodiment-2")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
