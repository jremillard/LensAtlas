"""Zoom lens, 10 elements, 39.01 to 220 mm, f/5.8 to 13.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d16
    1: (2.5, 4.68, 13.55, 9.272885),
    2: (12.95, 1.3, 7.38, 34.308127),
    3: (17.46, 0.68, 2.87, 104.389908),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 6.7526e-05, 2.6389e-09, 0.0),
    12: (0.0, 7.8475e-05, 1.8697e-07, 3.2046e-09),
}  # fmt: skip


def rows(d5, d8, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-26.04, 1.0, 1.69984),  # 1
        (100.0, 2.66, 1.84474),
        (-46.194, 0.1, None),
        (64.115, 3.0, 1.497),
        (-45.87, d5, None),  # 5
        (-29.652, 1.2, 1.83481),
        (14.552, 4.77, 1.86),
        (91.33, d8, None),
        (13.572, 1.4, 1.84666),
        (9.302, 6.43, 1.58636),  # 10
        (-29.451, d11, None),
        (-123.419, 2.8, 1.58547),
        (-30.219, 4.14, None),
        (-9.972, 1.0, 1.73511),
        (200.0, 2.01, 1.84666),  # 15
        (-363.92, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833963B2/embodiment-2")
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
