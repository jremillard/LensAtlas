"""Zoom lens, 11 elements, 4.8 to 95 mm, f/1.65 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21
    1: (0.8, 27.17, 9.89, 6.5),
    2: (20.27, 7.7, 4.24, 12.15),
    3: (26.42, 1.55, 14.3, 2.09),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9
    15: (-0.971802, -1.41237e-05, 0.0, 1.68899e-06, 0.0, 1.13104e-08, 0.0, -3.93385e-10),
    16: (-11.3015, -1.30222e-06, 0.0, 4.58682e-06, 0.0, -4.97281e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (65.534, 1.6, 1.84666),  # 1
        (27.639, 6.7, 1.6968),
        (INF, 0.17, None),
        (26.864, 3.4, 1.804),
        (66.684, d5, None),  # 5
        (77.463, 0.7, 1.883),
        (6.76, 1.95, None),
        (20.424, 0.6, 1.7725),
        (12.026, 1.84, None),
        (-22.172, 0.6, 1.7725),  # 10
        (40.052, 0.3, None),
        (16.128, 1.7, 1.94595),
        (217.453, d13, None),
        (INF, 1.2, None),
        (10.543, 4.5, 1.58313),  # 15
        (-22.615, 0.5, None),
        (26.128, 0.8, 1.80518),
        (10.802, d18, None),
        (18.581, 3.5, 1.51823),
        (-8.372, 0.6, 1.80518),  # 20
        (-14.422, d21, None),
        (INF, 2.25, 1.51633),
        (INF, 3.38, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248707B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
