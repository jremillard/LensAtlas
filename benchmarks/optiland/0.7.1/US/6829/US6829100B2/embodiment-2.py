"""Zoom lens, 8 elements, 39 to 140 mm, f/5.8 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14
    1: (2.3, 3.3, 14.44, 9.099404),
    2: (9.5, 3.3, 6.96, 27.96741),
    3: (11.5, 1.5, 6.41, 35.49195),
    4: (15.5, 0.5, 5.07, 42.01677),
    5: (16.9, 0.5, 3.17, 57.67611),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 6.9652e-05, -1.2665e-07, 0.0),
    11: (0.0, 5.9835e-05, -9.289e-07, 1.0123e-08),
    12: (0.0, -2.0328e-05, -8.0651e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-20.49, 1.2, 1.84666),  # 1
        (-30.306, 0.1, None),
        (36.119, 3.1, 1.48749),
        (-36.119, d4, None),
        (-31.225, 1.0, 1.883),  # 5
        (11.466, 2.68, 1.80518),
        (74.351, d7, None),
        (13.341, 1.93, 1.84666),
        (9.336, 4.2, 1.58636),
        (-25.111, d10, None),  # 10
        (43.284, 2.8, 1.58547),
        (-462.439, 5.11, None),
        (-9.944, 1.38, 1.72916),
        (-182.688, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829100B2/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
