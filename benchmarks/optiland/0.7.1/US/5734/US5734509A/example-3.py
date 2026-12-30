"""Zoom eyepiece, 5 elements, 8.35 to 16.7 mm, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.42  # no value depends on it

POSITIONS = {  # d3, d5, d8
    1: (2.4, 36.9, -13.6),
    2: (11.0, 25.6, -11.0),
    3: (18.0, 15.2, -7.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-10.7, 1e-05, -4e-08, 0.0, -5e-13),
}  # fmt: skip


def rows(d3, d5, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (65.6, 1.0, 1.79504),  # 1
        (17.0, 7.0, 1.62041),
        (-22.2, d3, None),
        (24.1, 6.0, 1.49108),
        (-29.4, d5, None),  # 5
        (-49.2, 1.0, 1.713),
        (10.8, 2.4, 1.80518),
        (25.7, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5734509A/example-3")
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
out["f_g1"] = None  # this program cannot calculate it
out["f_g2"] = None  # this program cannot calculate it
out["f_g3"] = None  # this program cannot calculate it
print(json.dumps(out))
