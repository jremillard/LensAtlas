"""Zoom lens, 13 elements, 36 to 103 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d25
    1: (2.285, 14.399, 3.028, 41.122),
    2: (9.236, 10.27, 2.183, 47.324),
    3: (13.128, 8.209, 1.779, 50.475),
    4: (16.289, 6.496, 1.507, 53.018),
    5: (19.971, 4.295, 1.19, 56.186),
    6: (23.354, 2.011, 1.119, 59.138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.439e-06, -6.965e-08, 4.212e-10, -1.669e-12),
}  # fmt: skip


def rows(d5, d12, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (113.125, 1.5, 1.86074),  # 1
        (58.096, 8.0, 1.5186),
        (-132.377, 0.1, None),
        (33.865, 3.8, 1.6516),
        (57.386, d5, None),  # 5
        (52.18, 1.5, 1.67025),
        (12.729, 5.1, None),
        (-25.386, 1.1, 1.7481),
        (33.461, 2.3, 1.86074),
        (164.298, 0.1, None),  # 10
        (26.737, 1.9, 1.80458),
        (48.903, d12, None),
        (INF, 1.0, None),
        (48.706, 3.5, 1.5186),
        (-40.457, 0.1, None),  # 15
        (20.794, 6.2, 1.50137),
        (-21.868, 3.0, 1.80384),
        (64.235, 5.6, None),
        (INF, d19, None),
        (-2358.593, 4.5, 1.65844),  # 20
        (-23.264, 0.1, None),
        (78.078, 3.3, 1.6228),
        (-53.919, 2.4, None),
        (-19.264, 1.2, 1.79631),
        (-205.722, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5337187A/embodiment")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
