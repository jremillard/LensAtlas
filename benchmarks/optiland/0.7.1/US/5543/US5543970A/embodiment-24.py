"""Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (33.891, 1.0, 11.5, 5.0, 17.49113),
    2: (16.508, 18.382, 8.974, 7.526, 17.49128),
    3: (2.0, 32.891, 11.062, 5.438, 17.49194),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -9.3831e-05, -4.7468e-07, -1.0598e-08),
    10: (0.0, -5.2279e-05, 1.0319e-07, -4.9502e-09),
    12: (0.0, -4.9583e-06, 6.9285e-10, -1.799e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (31.384, 1.5, 1.84666),  # 1
        (22.052, 1.4, None),
        (23.457, 5.2, 1.713),
        (237.229, d4, None),
        (-147.614, 1.2, 1.7725),  # 5
        (8.584, 3.7, None),
        (46.268, 2.2, 1.84666),
        (-129.592, d8, None),
        (INF, d9, None),
        (27.508, 7.5, 1.618),  # 10
        (-10.714, 1.5, 1.84666),
        (-16.956, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-24")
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
