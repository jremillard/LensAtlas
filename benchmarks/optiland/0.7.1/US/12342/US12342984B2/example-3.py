"""Endoscope objective, 6 elements, 1.702 to 1.728 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.085  # no value depends on it

POSITIONS = {  # object distance, d2, d11
    1: (70.0, 0.4698, 0.3495),
    2: (40.0, 0.39946, 0.41984),
    3: (28.0, 0.32941, 0.48989),
}

ASPHERES = {  # surface: K, A4, A6
    3: (3.8508, 0.0157, -0.016576),
    4: (-0.3652, 0.0592, 0.113),
    11: (-0.9439, -0.0204, 0.0),
}  # fmt: skip


def rows(d2, d11):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.4, 1.77067),  # 1
        (INF, d2, None),
        (3.274, 0.4, 1.59143),
        (0.7051, 0.4631, None),
        (2.0148, 0.514, 1.92336),  # 5
        (2.8558, 0.0748, None),
        (INF, 0.0, None),
        (INF, 0.4, 1.51825),
        (INF, 0.0357, None),
        (INF, 1.3335, 1.68084),  # 10
        (-1.4438, d11, None),
        (INF, 0.9315, 1.71615),
        (-2.0626, 0.35, 1.93429),
        (-5.6045, 0.5121, None),
        (5.7205, 0.8552, 1.59143),  # 15
        (INF, 0.03, None),
        (INF, 0.4, 1.51825),
        (INF, 0.6627, None),
        (INF, 0.4, 1.51825),
        (INF, 0.02, 1.5119),  # 20
        (INF, 0.4, 1.61349),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12342984B2/example-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
