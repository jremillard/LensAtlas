"""Zoom lens, 8 elements, 8.5 to 25 mm, f/2.6 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d7, d15, d17
    1: (2.0, 24.2, 5.46, 0.013757),
    2: (10.96, 11.56, 9.14, 0.015271),
    3: (13.34, 2.0, 16.32, 0.020447),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 1.187e-05, 1.976e-05, -1.868e-07),
    15: (0.0, 0.0003778, 2.325e-05, 0.0),
}  # fmt: skip


def rows(d2, d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (50.454, 3.81, 1.48749),  # 1
        (INF, d2, None),
        (29.491, 1.2, 1.883),
        (9.564, 7.23, None),
        (-24.821, 1.38, 1.64769),  # 5
        (12.727, 3.45, 1.84666),
        (-157.452, d7, None),
        (INF, 1.0, None),
        (13.589, 2.37, 1.67),
        (-1074.898, 0.1, None),  # 10
        (8.807, 2.89, 1.48749),
        (51.189, 1.0, 1.84666),
        (10.755, 1.69, None),
        (63.478, 1.61, 1.58913),
        (-75.906, d15, None),  # 15
        (INF, 15.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344931B1/embodiment-6")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
