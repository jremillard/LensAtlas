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
    1: (1.91, 0.3, 0.5055657),
    2: (0.47, 1.73, 0.5146384),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0012835, 0.0, 0.0),
    4: (0.0, -0.057036, 0.22879, -0.27586),
    5: (0.0, 0.34433, 0.0, 1.2837),
    8: (0.0, 0.011801, 0.010174, 0.0),
    9: (0.0, 0.010632, 0.0092579, 0.0),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-116.226, 0.7, 1.48749),  # 1
        (1.685, d2, None),
        (INF, 0.2, None),
        (0.95, 1.01, 1.497),
        (-8.761, 0.16, None),  # 5
        (9.147, 0.7, 1.7552),
        (2.14, d7, None),
        (19.977, 0.92, 1.49176),
        (-3.512, 0.1, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016119B2/embodiment-3")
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
