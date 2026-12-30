"""Zoom lens, 12 elements, 12.3 to 23.3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.58  # no value depends on it

POSITIONS = {  # object distance, d10, d12, d21
    1: (INF, 21.94721, 3.71354, 21.79509),
    2: (INF, 10.89371, 3.71354, 27.33571),
    3: (INF, 1.4464, 3.71354, 36.30622),
    4: (180.0, 24.02628, 1.63447, 21.79509),
    5: (173.27171, 12.97278, 1.63447, 27.33571),
    6: (179.55702, 3.52547, 1.63447, 36.30622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.25342e-05, 4.82093e-09, -3.47189e-10, 2.8052e-13),
    20: (1.0, -7.74621e-05, -1.96887e-07, -1.62436e-09, 0.0),
}  # fmt: skip


def rows(d10, d12, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (28.271, 1.85, 1.90366),  # 1
        (17.023, 0.05, 1.51358),
        (13.442, 5.9, None),
        (41.099, 1.5, 1.83481),
        (13.6, 5.77, None),  # 5
        (-110.0, 4.85, 1.56732),
        (-16.898, 1.2, 1.8042),
        (96.83, 0.8, None),
        (39.624, 4.74, 1.68893),
        (-39.624, d10, None),  # 10
        (62.789, 2.22, 1.713),
        (-113.0, d12, None),
        (INF, 1.89, None),
        (14.153, 5.8, 1.51823),
        (-43.751, 0.9, 1.83481),  # 15
        (31.24, 4.32, None),
        (16.57, 1.0, 1.90366),
        (10.7, 6.2, 1.497),
        (-19.0, 0.62, None),
        (-34.84, 1.2, 1.8061),  # 20
        (171.5, d21, None),
        (INF, 2.79, 1.5168),
        (INF, 1.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8045275B2/table-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
