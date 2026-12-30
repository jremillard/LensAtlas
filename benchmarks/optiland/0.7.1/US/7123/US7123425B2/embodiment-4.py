"""Zoom lens with a folding prism, 4.1 to 12.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.21  # no value depends on it

POSITIONS = {  # d7, d10, d11, d16
    1: (1.0, 7.79, 5.7, 1.18),
    2: (4.79, 4.0, 3.64, 3.24),
    3: (7.79, 1.0, 1.0, 5.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00028917, 5.5062e-06, -3.3711e-08),
    2: (0.0, -0.00017221, 4.1469e-06, 1.7618e-07),
    6: (0.0, -6.2004e-05, -6.2178e-07, 1.6587e-08),
    8: (0.0, 0.00022669, -2.6936e-07, -7.9278e-09),
    12: (0.0, -0.00076279, -1.4496e-05, -1.1231e-06),
    14: (0.0, -0.00056762, -1.9175e-05, 4.6853e-07),
}  # fmt: skip


def rows(d7, d10, d11, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-525.35, 0.7, 1.8467),  # 1
        (8.83, 1.08, None),
        (INF, 4.6, 1.8467),
        (INF, 4.6, 1.8467),
        (INF, 0.1, None),  # 5
        (34.74, 2.06, 1.762),
        (-10.58, d7, None),
        (-10.04, 0.7, 1.6204),
        (8.5, 1.26, 1.7552),
        (17.3, d10, None),  # 10
        (INF, d11, None),
        (4.99, 3.26, 1.4875),
        (-12.81, 0.24, None),
        (7.51, 3.52, 1.4875),
        (-4.94, 0.7, 1.7552),  # 15
        (3.94, d16, None),
        (6.93, 1.42, 1.6668),
        (-52.65, 1.16, None),
        (INF, 0.16, None),
        (INF, 0.1, 1.5163),  # 20
        (INF, 0.6, None),
        (INF, 0.5, 1.5163),
        (INF, 1.04, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123425B2/embodiment-4")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
