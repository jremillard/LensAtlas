"""Zoom lens, 4 elements, 2 to 4 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.1  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (1.89, 0.3, 0.5038996),
    2: (0.44, 1.74, 0.5139259),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0035237, 0.0, 0.0),
    4: (0.0, -0.045808, 0.20903, -0.36172),
    5: (0.0, 0.35063, 0.0, 0.65559),
    8: (0.0, 0.0080078, 0.0081083, 0.0),
    9: (0.0, 0.01061, 0.007098, 0.0),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (132.171, 0.7, 1.49176),  # 1
        (1.641, d2, None),
        (INF, 0.2, None),
        (0.944, 1.01, 1.48749),
        (-10.097, 0.16, None),  # 5
        (12.304, 0.7, 1.62004),
        (2.253, d7, None),
        (16.346, 0.94, 1.49176),
        (-3.851, 0.1, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016119B2/embodiment-2")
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
