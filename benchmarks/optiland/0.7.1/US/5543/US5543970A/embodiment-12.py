"""Zoom lens, 8 elements, 52.4 to 9.25 mm, f/2.16 to 1.63. Optiland 0.7.1.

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
    1: (28.686, 3.0, 5.8, 5.0, 7.539885),
    2: (10.817, 20.869, 3.737, 7.063, 7.539659),
    3: (2.001, 29.686, 5.715, 5.085, 7.53984),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00014724, 3.9708e-07, -4.094e-08),
    17: (0.0, 6.6529e-06, 4.7942e-08, -1.2138e-08),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (30.859, 1.5, 1.84666),  # 1
        (20.315, 1.4, None),
        (21.694, 5.3, 1.713),
        (18853.695, d4, None),
        (-49.866, 1.1, 1.7725),  # 5
        (8.688, 2.5, None),
        (13.913, 3.4, 1.84666),
        (24.536, d8, None),
        (INF, d9, None),
        (33.956, 2.8, 1.713),  # 10
        (-81.878, 0.1, None),
        (12.759, 4.0, 1.7725),
        (57.935, 0.7, None),
        (-222.389, 3.2, 1.80518),
        (9.752, 1.5, None),  # 15
        (22.195, 3.0, 1.7725),
        (-36.519, d17, None),
        (INF, 5.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-12")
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
