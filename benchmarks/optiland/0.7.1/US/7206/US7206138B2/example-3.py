"""Zoom lens, 7 elements, 5.9 to 17.4 mm, f/2.88 to 5.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12
    1: (14.78, 4.96),
    2: (7.04, 9.41),
    3: (2.3, 17.39),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.072, -0.000526, -1.33e-06, -7.94e-07),
    8: (-2.3238, -0.000181, -3.3e-06, -2.09e-08),
    13: (-5.0585, -0.000394, 1.48e-05, -4.5e-07),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (32.3577, 0.8, 1.81078),  # 1
        (7.5927, 1.37, None),
        (11.4778, 1.0, 1.5112),
        (5.45, 1.99, None),
        (8.729, 2.06, 1.79173),  # 5
        (16.7082, d6, None),
        (INF, 0.8, None),
        (9.3478, 2.44, 1.5112),
        (-10.8226, 0.2, None),
        (4.4874, 2.05, 1.48915),  # 10
        (9.7367, 0.8, 1.85504),
        (3.5568, d12, None),
        (107.9537, 2.07, 1.5112),
        (-12.1492, 2.36, None),
        (INF, 0.96, 1.54979),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51825),
        (INF, 0.59, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206138B2/example-3")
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
