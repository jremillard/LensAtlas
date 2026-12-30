"""Endoscope objective, 5 elements, 1 to 0.977 mm, f/8.2 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d7, d10
    1: (13.262, 0.62, 0.409),
    2: (3.316, 0.401, 0.628),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.10155127, -0.037152932, 0.0026922216, 0.00088580013),
    2: (0.0, -0.17185666, 0.78355761, -0.36399038, -0.51535956),
}  # fmt: skip


def rows(d7, d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (7.142, 0.357, 1.85135),  # 1
        (0.845, 0.63, None),
        (-22.588, 2.542, 1.89286),
        (-4.064, 0.0, None),
        (INF, 0.138, None),  # 5
        (-3.946, 0.954, 1.618),
        (-1.558, d7, None),
        (-26.081, 0.99, 1.59522),
        (-1.135, 0.408, 1.89286),
        (-1.957, d10, None),  # 10
        (INF, 3.265, 1.5592),
        (INF, 0.306, 1.51633),
        (INF, 0.05, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12153204B2/example-1")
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
