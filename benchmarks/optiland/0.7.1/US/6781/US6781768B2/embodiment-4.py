"""Zoom lens, 6 elements, 5 to 14.3 mm, f/2.7 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (16.88, 2.2, 0.015016),
    2: (7.8, 6.18, 0.023363),
    3: (2.54, 12.77, 0.043949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.41384e-05, 1.39743e-06, 3.22843e-07),
    4: (0.0, -0.000325753, 2.84317e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (554.227, 0.8, 1.7725),  # 1
        (6.253, 2.17, None),
        (23.979, 2.0, 1.68893),
        (-42.308, d4, None),
        (INF, 0.6, None),  # 5
        (14.2, 3.77, 1.6968),
        (-22.274, 0.2, None),
        (5.736, 2.8, 1.6968),
        (-4.941, 1.48, 1.7495),
        (3.605, d10, None),  # 10
        (15.155, 2.0, 1.6968),
        (-20.71, 2.8, None),
        (INF, 2.0, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6781768B2/embodiment-4")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
