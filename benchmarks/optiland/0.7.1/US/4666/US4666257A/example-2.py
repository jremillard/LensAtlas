"""Zoom lens, 15 elements, 36.2 to 101.9 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d28
    1: (1.55, 19.9, 1.03, 38.32419),
    2: (13.57, 7.88, 9.97, 38.3702),
    3: (19.7, 1.75, 14.89, 38.40327),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    23: (0.0, -0.0007313, 1.264e-05, -2.647e-08, 1.449e-10, 2.233e-12),
}  # fmt: skip


def rows(d5, d13, d23, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (147.21, 2.3, 1.80518),  # 1
        (56.68, 7.43, 1.6516),
        (-173.13, 0.12, None),
        (31.76, 3.5, 1.58913),
        (54.26, d5, None),  # 5
        (96.59, 1.2, 1.8061),
        (15.31, 5.27, None),
        (-38.12, 1.2, 1.883),
        (95.63, 0.14, None),
        (32.0, 4.51, 1.80518),  # 10
        (-32.05, 0.85, None),
        (-21.85, 1.2, 1.7725),
        (-83.13, d13, None),
        (INF, 1.0, None),
        (55.73, 2.39, 1.6516),  # 15
        (-214.99, 0.1, None),
        (34.1, 2.54, 1.6968),
        (131.87, 0.1, None),
        (22.79, 6.74, 1.51742),
        (-159.42, 4.8, 1.84666),  # 20
        (17.73, 2.59, None),
        (42.0, 3.12, 1.59551),
        (-39.82, d23, None),
        (23.65, 1.51, 1.59551),
        (27.21, 2.13, None),  # 25
        (-473.23, 1.32, 1.804),
        (31.1, 2.7, 1.61293),
        (105.43, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666257A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
