"""Zoom lens, 10 elements, 5.95 to 28.09 mm, f/2.9 to 5.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d17, d19, d23
    1: (33.41, 1.0, 1.64, 3.09, 0.997797),
    2: (11.37, 2.26, 1.61, 11.78, 0.980703),
    3: (1.03, 5.97, 2.63, 28.21, 1.005123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.25588e-05, -3.09028e-07, 2.24626e-08, -1.69239e-10),
    4: (0.0, -0.000222719, -2.65814e-06, 6.13052e-08, -7.1159e-10),
    10: (0.0, -5.67844e-05, -1.14558e-06, 1.38465e-09, -1.05783e-10),
    13: (0.0, -5.63408e-05, 3.52892e-06, -1.01261e-07, 2.88418e-09),
    18: (0.0, -1.67335e-05, -3.17407e-07, 1.85817e-08, -2.09279e-10),
}  # fmt: skip


def rows(d6, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (16.332, 1.31, 1.7725),  # 1
        (8.311, 5.55, None),
        (975.319, 1.08, 1.7725),
        (10.293, 1.04, None),
        (22.119, 2.35, 1.84666),  # 5
        (399.235, d6, None),
        (13.558, 3.12, 1.72825),
        (10.304, 3.0, 1.48749),
        (-95.784, 1.9, None),
        (10.029, 2.69, 1.58913),  # 10
        (89.866, d11, None),
        (INF, 1.5, None),
        (500.0, 0.8, 1.607),
        (8.505, 6.05, None),
        (11.333, 3.82, 1.5168),  # 15
        (-8.099, 0.8, 1.834),
        (258.976, d17, None),
        (37.005, 1.92, 1.84666),
        (-50.029, d19, None),
        (INF, 0.93, 1.54892),  # 20
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7777967B2/embodiment-4")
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
