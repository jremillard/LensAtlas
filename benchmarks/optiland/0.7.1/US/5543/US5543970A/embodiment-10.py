"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.24 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (31.304, 1.9, 7.0, 5.0, 10.964039),
    2: (14.487, 12.967, 3.302, 8.698, 10.965807),
    3: (2.0, 21.204, 6.638, 5.362, 10.966072),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00030807, -1.61e-06, -5.5189e-08),
    10: (0.0, -2.3193e-05, -1.0895e-07, -2.6703e-10),
    14: (0.0, -0.00013036, 2.1448e-08, 1.2126e-09),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (31.679, 1.5, 1.84666),  # 1
        (20.698, 1.3, None),
        (22.177, 5.1, 1.713),
        (-1146.973, d4, None),
        (-27.283, 1.1, 1.7725),  # 5
        (7.901, 3.3, None),
        (18.957, 1.9, 1.84666),
        (67.117, d8, None),
        (INF, d9, None),
        (15.206, 5.2, 1.691),  # 10
        (-79.015, 4.4, None),
        (-32.176, 1.3, 1.84666),
        (28.137, 1.5, None),
        (23.931, 4.5, 1.60311),
        (-15.949, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-10")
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
