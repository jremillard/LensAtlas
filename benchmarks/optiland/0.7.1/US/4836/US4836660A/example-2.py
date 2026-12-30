"""Zoom lens, 8 elements, 36.1 to 68 mm, f/3.6 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (11.57, 13.011348),
    2: (6.92, 27.737983),
    3: (3.72, 46.853499),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 5.2816e-05, 4.9555e-07, -3.0922e-09, 6.2463e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (37.591, 1.63, 1.744),  # 1
        (100.449, 1.56, None),
        (-21.079, 1.3, 1.83481),
        (-38.056, 0.51, None),
        (-21.057, 6.5, 1.7725),  # 5
        (-21.354, 2.21, None),
        (25.315, 4.26, 1.51742),
        (-10.575, 2.5, 1.80518),
        (-18.319, d9, None),
        (-41.652, 0.5, 1.54814),  # 10
        (-41.652, 2.7, 1.80518),
        (-18.804, 2.86, None),
        (-10.71, 1.2, 1.883),
        (-59.292, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4836660A/example-2")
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
