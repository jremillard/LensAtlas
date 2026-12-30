"""Zoom lens, 5 elements, 39.38 to 67.47 mm, f/6.44 to 11.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.534, 9.18882),
    2: (6.113, 21.627425),
    3: (2.7, 38.080365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 8.2035e-05, 3.1574e-07, 2.4491e-09, 2.283e-11),
    8: (0.0, 6.8982e-05, 8.1112e-07, -6.4267e-09, 1.1991e-10),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-28.8751, 1.0, 1.58423),  # 1
        (182.923, 0.2, None),
        (26.6331, 5.7131, 1.51633),
        (-38.5448, 0.6, None),
        (-108.4731, 5.5936, 1.49241),  # 5
        (-15.5471, 1.0, None),
        (INF, d7, None),
        (-157.5688, 2.0, 1.49241),
        (-291.5649, 6.9244, None),
        (-8.7684, 3.0719, 1.49241),  # 10
        (-25.2136, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786945A/example-6")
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
