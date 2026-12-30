"""Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.28 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d10, d11, d17, d19
    1: (26.906, 1.5, 6.0, 6.0, 13.785308),
    2: (13.039, 15.367, 2.407, 9.593, 13.787089),
    3: (1.0, 27.406, 5.353, 6.647, 13.786958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -5.3927e-05, 3.5786e-08, -2.3485e-09),
    17: (0.0, 2.1957e-05, 7.4721e-08, -1.2133e-09),
}  # fmt: skip


def rows(d4, d10, d11, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (31.437, 1.4, 1.84666),  # 1
        (20.972, 1.5, None),
        (22.864, 4.9, 1.713),
        (-359.037, d4, None),
        (49.216, 1.0, 1.7725),  # 5
        (13.73, 2.3, None),
        (-21.802, 1.0, 1.713),
        (19.719, 1.6, None),
        (23.785, 2.1, 1.84666),
        (190.429, d10, None),  # 10
        (INF, d11, None),
        (29.251, 3.5, 1.7725),
        (-32.011, 4.6, None),
        (-21.532, 1.6, 1.80518),
        (19.646, 1.4, None),  # 15
        (33.168, 6.0, 1.7725),
        (-13.621, d17, None),
        (INF, 4.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-17")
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
