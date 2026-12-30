"""Zoom lens, 8 elements, 29 to 78.08 mm, f/3.6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (3.36, 12.25, 8.3),
    2: (6.9, 6.0, 28.17),
    3: (9.69, 2.75, 53.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -4.0328626e-05, -3.0242012e-07, 1.4154205e-09),
    10: (0.0, 7.6751422e-05, 9.2777629e-08, 1.4241736e-09),
    11: (0.0, 4.4758114e-05, 2.2807597e-07, 6.4325486e-10),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-48.126, 1.5, 1.834),  # 1
        (827.145, 2.02, None),
        (86.943, 4.0, 1.6968),
        (-35.944, d4, None),
        (-21.729, 1.5, 1.73077),  # 5
        (21.987, 2.43, 1.80518),
        (109.603, 3.85, None),
        (16.557, 2.3, 1.80518),
        (11.098, 6.38, 1.58913),
        (-16.145, d10, None),  # 10
        (-44.354, 3.42, 1.68893),
        (-19.176, 2.5, None),
        (-11.58, 1.4, 1.7725),
        (228.86, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315439A/example-4")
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
