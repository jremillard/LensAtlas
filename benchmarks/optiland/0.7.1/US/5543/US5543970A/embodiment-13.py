"""Zoom lens, 8 elements, 52.5 to 9.25 mm, f/2.26 to 1.63. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (27.781, 2.9, 6.1, 5.0, 11.877187),
    2: (13.608, 17.073, 2.55, 8.55, 11.87433),
    3: (2.0, 28.681, 5.106, 5.994, 11.873353),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00014744, -3.3281e-07, -3.9797e-08),
    16: (0.0, -5.077e-05, 8.2764e-08, -2.6199e-10),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (30.956, 1.5, 1.84666),  # 1
        (20.655, 1.4, None),
        (22.367, 5.1, 1.713),
        (-518.546, d4, None),
        (-48.256, 1.1, 1.7725),  # 5
        (8.438, 2.1, None),
        (12.788, 3.0, 1.84666),
        (22.14, d8, None),
        (INF, d9, None),
        (17.606, 3.6, 1.7725),  # 10
        (-908.042, 6.2, None),
        (-16.748, 3.2, 1.80518),
        (24.715, 1.1, None),
        (147.895, 2.7, 1.691),
        (-35.094, 0.1, None),  # 15
        (23.471, 4.0, 1.713),
        (-21.402, d17, None),
        (INF, 5.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-13")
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
