"""Zoom lens, 11 elements, 1 to 7.59 mm, f/2.05 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.14, 2.25, 0.74, 0.55, 0.2450318),
    2: (1.44, 0.94, 0.31, 0.98, 0.2537274),
    3: (2.21, 0.18, 0.71, 0.58, 0.2271339),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.067762, -0.018094, -0.014784),
    17: (0.0, 0.033926, -0.016544, -0.13663),
    19: (0.0, 0.048186, 0.47864, -0.93176),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.1978, 0.1382, 1.80518),  # 1
        (2.573, 0.553, 1.51633),
        (-25.9102, 0.023, None),
        (2.8372, 0.4147, 1.804),
        (23.1073, d5, None),  # 5
        (-13.7908, 0.0768, 1.883),
        (0.8774, 0.2611, None),
        (-1.2666, 0.0768, 1.51823),
        (1.1383, 0.2688, 1.80518),
        (-13.6177, d10, None),  # 10
        (INF, 0.15, None),
        (1.2741, 0.4762, 1.51633),
        (-19.129, d13, None),
        (1.7709, 0.0922, 1.84666),
        (0.9293, 0.023, None),  # 15
        (1.0077, 0.4608, 1.6228),
        (-4.0116, d17, None),
        (8.3832, 0.0768, 1.76182),
        (1.9874, 0.4608, None),
        (INF, 0.8602, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5299064A/example-2")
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
