"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.21 to 1.63. Optiland 0.7.1.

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
    1: (29.588, 1.4, 5.2, 5.0, 13.854098),
    2: (14.374, 16.615, 2.472, 7.728, 13.853402),
    3: (2.0, 28.988, 5.092, 5.108, 13.853075),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00011201, -1.2401e-07, -2.0029e-08),
    11: (0.0, 4.6016e-05, 1.5437e-08, 4.424e-10),
    15: (0.0, 2.26e-05, 1.0442e-07, 9.573e-11),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (29.9, 1.5, 1.84666),  # 1
        (20.516, 1.4, None),
        (21.94, 5.1, 1.713),
        (557.631, d4, None),
        (-96.505, 1.2, 1.7725),  # 5
        (8.387, 3.7, None),
        (67.547, 1.9, 1.84666),
        (-101.241, d8, None),
        (INF, d9, None),
        (63.966, 3.0, 1.713),  # 10
        (-31.391, 7.5, None),
        (-191.234, 1.3, 1.84666),
        (23.352, 1.3, None),
        (24.795, 5.7, 1.618),
        (-15.497, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-7")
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
