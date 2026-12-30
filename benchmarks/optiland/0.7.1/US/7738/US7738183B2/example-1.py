"""Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (20.76316, 3.36712, 5.05574, 0.50213),
    2: (5.31168, 14.08205, 4.58519, 0.504654),
    3: (1.81031, 25.66548, 3.24514, 0.510216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.66903, 0.000882464, 8.8309e-07, -5.66131e-08, 1.40747e-09),
    8: (-0.296947, -3.00436e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (27.325, 1.8, 1.882997),  # 1
        (5.353, 2.69, None),
        (9.464, 1.75, 1.92286),
        (15.89, d4, None),
        (INF, 0.4, None),  # 5
        (9.634, 1.5, 1.48749),
        (40.425, 0.1, None),
        (6.412, 2.5, 1.83),
        (-25.348, 0.85, 1.8061),
        (4.64, 0.7, None),  # 10
        (19.974, 1.3, 1.531717),
        (-18.865, d12, None),
        (22.455, 1.2, 1.83),
        (-216.299, d14, None),
        (INF, 1.0, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738183B2/example-1")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
