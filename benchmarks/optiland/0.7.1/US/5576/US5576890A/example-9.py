"""Zoom lens, 17 elements, 28.8 to 77.35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d21, d29
    1: (42.81, 1.95, 11.11, 47.633587),
    2: (13.44, 10.8, 6.26, 52.485683),
    3: (1.65, 19.65, 1.41, 57.336402),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.90348e-07, 2.99605e-10, -1.28883e-13),
    29: (0.0, 1.86774e-06, 6.79916e-09, -7.60901e-12),
}  # fmt: skip


def rows(d7, d15, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (82.212, 2.2, 1.83481),  # 1
        (40.145, 16.0, None),
        (-734.079, 2.0, 1.83481),
        (32.424, 5.5, 1.84666),
        (65.788, 1.5, None),  # 5
        (49.287, 3.0, 1.84666),
        (61.693, d7, None),
        (77.96, 1.5, 1.84666),
        (31.802, 7.5, 1.713),
        (-198.781, 0.1, None),  # 10
        (77.219, 5.5, 1.7725),
        (-168.989, 1.4, 1.84666),
        (357.536, 0.1, None),
        (50.032, 4.5, 1.7725),
        (1036.923, d15, None),  # 15
        (INF, 1.0, None),
        (159.183, 4.1, 1.84666),
        (-28.287, 1.1, 1.7725),
        (53.088, 2.9, None),
        (-34.394, 1.1, 1.83481),  # 20
        (122.601, d21, None),
        (-152.863, 1.4, 1.84666),
        (-275.361, 3.8, 1.713),
        (-31.874, 0.1, None),
        (-92.992, 2.8, 1.6968),  # 25
        (-57.447, 0.1, None),
        (126.107, 5.0, 1.713),
        (-38.422, 1.4, 1.84666),
        (-550.494, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-9")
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
