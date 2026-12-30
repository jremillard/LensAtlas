"""Zoom projection lens, 11 elements, 16.74 to 26.7 mm, f/2.21 to 2.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (21.88, 0.5, 33.5, -0.4622671),
    2: (11.69, 2.17, 38.54, -0.5583417),
    3: (3.67, 4.61, 44.48, -0.7077995),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (-215.9165614, 0.0016287301, -0.0013393965, 0.00041783341, -5.6796213e-05, 1.7385895e-06, 3.7114769e-07, -2.6615855e-08, -1.3336433e-09, 1.2436743e-10),
    15: (-484.9157409, 0.0016032325, -0.0015713781, 0.00048880234, -5.7149848e-05, 6.5518823e-09, 4.2170928e-07, 1.8090702e-08, -7.2873053e-09, 3.5511789e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (85.678, 4.8, 1.51633),  # 1
        (1834.292, 0.5, None),
        (44.849, 2.0, 1.6516),
        (20.351, 5.01, None),
        (83.172, 1.4, 1.744),  # 5
        (22.503, 3.46, None),
        (110.743, 3.0, 1.78472),
        (-115.394, 1.3, 1.58913),
        (34.851, d9, None),
        (80.877, 2.85, 1.83481),  # 10
        (-101.83, 26.1, None),
        (39.338, 4.07, 1.58913),
        (-31.928, d13, None),
        (-46.651, 1.5, 1.68893),
        (-49.128, 1.79, None),  # 15
        (-20.908, 1.2, 1.78472),
        (82.725, 1.07, None),
        (133.987, 3.64, 1.51633),
        (-33.571, 0.54, None),
        (-56.039, 3.73, 1.62004),  # 20
        (-19.282, d21, None),
        (INF, 3.0, None),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529036B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
