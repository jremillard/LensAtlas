"""Zoom lens, 10 elements, 39.105 to 86.988 mm, f/2.9 to 5.75. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d18
    1: (5.3021, 15.6321, 7.497),
    2: (18.8355, 1.0, 52.069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-38.39082604, 5.44261227e-05, 3.026266984e-08, 1.592650344e-09, -3.490673624e-12),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-29.337, 2.0, 1.84666),  # 1
        (-44.822, 0.1, None),
        (955.2, 2.24, 1.56907),
        (-35.205, d4, None),
        (-26.633, 0.8, 1.63854),  # 5
        (10.233, 3.83, 1.81474),
        (84.706, 3.01, None),
        (168.981, 5.5, 1.64),
        (-30.203, 0.12, None),
        (-93.125, 4.64, 1.56907),  # 10
        (-11.685, 1.21, 1.84666),
        (-19.154, d12, None),
        (-116.015, 2.21, 1.84666),
        (-40.535, 0.12, None),
        (-304.332, 1.2, 1.63854),  # 15
        (42.413, 7.59, None),
        (-20.07, 1.2, 1.7725),
        (-58.834, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956185A/example-1")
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
print(json.dumps(out))
