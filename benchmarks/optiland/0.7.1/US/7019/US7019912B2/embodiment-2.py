"""Zoom lens, 4 elements, 3.2 to 6 mm, f/2.8 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (4.61, 0.49, 1.0, 1.01),
    2: (1.87, 3.18, 1.04, 1.01),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.009889, -0.00061441, -0.0065961),
    4: (0.0, 0.036996, -0.015358, 0.0),
    6: (-1.0, -0.0043208, 0.010971, 0.0056885),
    7: (0.0, 0.011022, -0.00048656, 0.0),
    8: (0.0, 0.037488, -0.0052165, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 0.8, 1.48749),  # 1
        (3.094, d2, None),
        (1.943, 1.77, 1.48749),
        (-1.933, 0.27, None),
        (-2.058, 0.7, 1.58547),  # 5
        (9.99, d6, None),
        (6.879, 1.39, 1.49176),
        (-13.615, d8, None),
        (INF, 0.5, 1.51633),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7019912B2/embodiment-2")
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
