"""Zoom lens, 8 elements, 24.7 to 47 mm, f/4 to 7.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (13.6683, 5.942482),
    2: (8.0201, 18.321721),
    3: (4.5619, 32.741217),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.752e-05, -1.528e-07, 1.863e-09, -2.984e-11),
}  # fmt: skip


def rows(d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (646.314, 1.4, 1.5186),  # 1
        (14.895, 5.94, None),
        (56.368, 2.0, 1.56384),
        (-394.173, 0.45, None),
        (12.463, 3.0, 1.60717),  # 5
        (143.065, 1.5, None),
        (-20.295, 3.3, 1.79631),
        (9.059, 4.58, 1.5186),
        (-22.896, 0.2, None),
        (28.452, 2.81, 1.5186),  # 10
        (-15.372, d11, None),
        (-28.348, 2.3, 1.80384),
        (-17.74, 4.17, None),
        (-10.896, 1.3, 1.77279),
        (-102.351, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-12")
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
