"""Zoom lens, 10 elements, 3.01 to 66.285 mm, f/1.668 to 2.996. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 21.74, 8.3148, 2.005, 3.61841),
    2: (17.518, 4.922, 2.178, 8.172, 3.612848),
    3: (20.448, 1.992, 6.026, 4.294, 3.59491),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-5.6032, -0.000842949, -6.22297e-06),
    11: (0.16411, -0.000365163, 8.68619e-07),
    12: (2.79962, 0.000313877, 6.21387e-06),
    17: (-70.3821, -0.000139134, 4.91233e-06),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (39.11, 0.8, 1.80518),  # 1
        (20.45, 5.0, 1.58913),
        (-195.14, 0.15, None),
        (18.87, 2.8, 1.60311),
        (51.4, d5, None),  # 5
        (51.4, 0.6, 1.805),
        (4.32, 2.62, None),
        (-9.02, 0.8, 1.60602),
        (5.3, 2.1, 1.80518),
        (55.17, d10, None),  # 10
        (7.44, 3.45, 1.60602),
        (-17.74, 0.45, None),
        (25.09, 0.6, 1.80518),
        (8.03, d14, None),
        (9.86, 0.6, 1.68893),  # 15
        (5.19, 2.55, 1.60602),
        (-30.85, d17, None),
        (INF, 2.8, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519094B1/example-1")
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
