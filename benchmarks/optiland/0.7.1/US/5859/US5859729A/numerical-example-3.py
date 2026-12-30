"""Zoom lens, 8 elements, 28.9 to 77.18 mm, f/4.42 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (2.34, 15.15, 5.18, 40.10046),
    2: (11.19, 7.47, 4.09, 49.62632),
    3: (21.57, 1.5, 3.43, 57.12268),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 6.434e-05, 3.126e-07, -2.118e-09, 5.641e-11),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (36.31, 1.5, 1.84665),  # 1
        (27.07, 0.16, None),
        (27.55, 6.3, 1.71299),
        (136.34, d4, None),
        (99.37, 1.1, 1.71299),  # 5
        (11.26, 5.52, None),
        (-112.32, 1.0, 1.71299),
        (24.51, 0.12, None),
        (17.19, 3.1, 1.76182),
        (81.14, d10, None),  # 10
        (INF, 0.5, None),
        (18.98, 3.25, 1.71999),
        (-17.39, 0.08, None),
        (-16.95, 1.0, 1.78472),
        (-385.26, 4.36, None),  # 15
        (INF, d16, None),
        (-63.59, 2.0, 1.49171),
        (-32.42, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5859729A/numerical-example-3")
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
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
