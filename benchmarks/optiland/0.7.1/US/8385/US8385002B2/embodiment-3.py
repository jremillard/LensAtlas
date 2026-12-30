"""Zoom lens, 12 elements, 18.55 to 53.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d3, d9, d11, d18, d22
    1: (1.847, 15.874, 2.51, 5.708, 21.07),
    2: (12.0, 8.822, 2.769, 4.541, 29.455),
    3: (25.328, 2.026, 3.82, 3.362, 45.509),
}

ASPHERES = {  # surface: K, A4, A6
    20: (-1.0, 7.56671e-05, 3.60183e-07),
}  # fmt: skip


def rows(d3, d9, d11, d18, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (66.259, 2.0, 1.80518),  # 1
        (39.809, 4.93, 1.6968),
        (860.809, d3, None),
        (79.706, 1.2, 1.713),
        (10.645, 6.4, None),  # 5
        (-51.94, 1.1, 1.6779),
        (27.617, 0.19, None),
        (18.534, 4.41, 1.80518),
        (82.504, d9, None),
        (132.15, 1.8, 1.6779),  # 10
        (-37.919, d11, None),
        (INF, 0.1, None),
        (13.288, 3.43, 1.51633),
        (-32.398, 0.68, 1.80518),
        (59.635, 3.27, None),  # 15
        (122.239, 2.59, 1.8061),
        (-18.348, 0.55, 1.7432),
        (50.261, d18, None),
        (30.419, 3.32, 1.58313),
        (-27.758, 1.69, None),  # 20
        (-24.094, 1.56, 1.79952),
        (-402.408, d22, None),
        (INF, 2.24, 1.51633),
        (INF, 0.1, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8385002B2/embodiment-3")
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
