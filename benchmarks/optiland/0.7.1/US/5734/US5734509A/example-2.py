"""Zoom eyepiece, 5 elements, 9.3 to 21 mm, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d5, d8
    1: (3.0, 42.7, -17.9),
    2: (13.8, 26.9, -12.9),
    3: (21.2, 12.1, -5.5),
}

ASPHERES = {  # surface: K, A4
    5: (-10.2, 2e-06),
}  # fmt: skip


def rows(d3, d5, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-416.5, 1.0, 1.7552),  # 1
        (17.8, 5.8, 1.62041),
        (-16.9, d3, None),
        (36.2, 4.0, 1.713),
        (-45.9, d5, None),  # 5
        (-39.7, 2.5, 1.62041),
        (15.8, 1.0, 1.7552),
        (40.0, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5734509A/example-2")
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
