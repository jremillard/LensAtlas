"""Zoom lens, 9 elements, 25.5 to 49 mm, f/3.47 to 4.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17, d19
    1: (23.11846, 7.95829, 0.46783, 39.736719),
    2: (10.7069, 9.59439, 11.24329, 39.736735),
    3: (1.65476, 3.5147, 26.37513, 39.736757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.441, 1.93e-07, 3.18e-09, -3e-12, 8e-14),
}  # fmt: skip


def rows(d6, d8, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (79.6622, 3.0, 1.61272),  # 1
        (14.9036, 5.9348, None),
        (30.1296, 2.3751, 1.79668),
        (22.5872, 4.5, None),
        (22.4103, 4.0, 1.73038),  # 5
        (33.2972, d6, None),
        (143.1473, 1.6, 1.49782),
        (-38.4004, d8, None),
        (INF, 0.5, None),
        (21.8482, 5.0, 1.56013),  # 10
        (-55.8544, 0.9429, None),
        (-28.8504, 7.5429, 1.68893),
        (26.3305, 1.8333, None),
        (-46.0254, 2.8452, 1.59319),
        (-18.8797, 1.5, None),  # 15
        (-91.7202, 2.13, 1.49782),
        (-36.7451, d17, None),
        (161.9599, 2.0, 1.5168),
        (432.1271, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-21")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
