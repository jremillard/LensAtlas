"""Endoscope objective, 6 elements, 1 to 0.967 mm, f/7.5 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.048  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (15.223, 0.689, 0.392),
    2: (2.537, 0.355, 0.726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.14745937, -0.20620125, 0.12199511, -0.022199092),
    2: (0.0, -0.19571303, 0.97477283, -3.0360557, 0.59481829),
}  # fmt: skip


def rows(d8, d11):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (2.691, 0.355, 1.88202),  # 1
        (0.673, 0.565, None),
        (-5.814, 0.532, 1.883),
        (0.962, 1.137, 1.74),
        (-2.8713, 0.146, None),  # 5
        (INF, 0.086, None),
        (-5.299, 0.763, 1.497),
        (-1.067, d8, None),
        (-18.047, 0.924, 1.618),
        (-1.084, 0.406, 1.85896),  # 10
        (-2.0798, d11, None),
        (INF, 3.248, 1.5592),
        (INF, 0.304, 1.51633),
        (INF, 0.051, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12153204B2/example-2")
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
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
