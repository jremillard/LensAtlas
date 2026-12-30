"""Zoom lens, 7 elements, 27.9 to 72.4 mm, f/4.66 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.13, 7.891, 6.237258),
    2: (10.348, 1.109, 37.41392),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.324, -0.00029471, 1.5965e-06, -2.3751e-07, 1.1018e-08),
    12: (-0.6991, 9.9874e-05, 7.3384e-07, -1.1891e-08, 1.5639e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (12.517, 2.649, 1.72),  # 1
        (37.286, 1.16, None),
        (44.419, 1.0, 1.84666),
        (16.809, d4, None),
        (INF, 0.641, None),  # 5
        (-10.337, 1.385, 1.755),
        (-29.356, 0.154, None),
        (19.843, 2.48, 1.48749),
        (-19.843, 0.453, None),
        (-76.923, 2.814, 1.56384),  # 10
        (-11.058, d11, None),
        (-13.957, 2.624, 1.72151),
        (-12.361, 1.462, None),
        (-9.785, 1.4, 1.6968),
        (-250.0, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-13")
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
