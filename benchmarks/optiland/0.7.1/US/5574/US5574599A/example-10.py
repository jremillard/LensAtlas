"""Zoom lens, 10 elements, 21.17 to 29.58 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d19
    1: (8.09, 6.12, 9.066082),
    2: (4.8, 5.38, 12.524387),
    3: (2.57, 4.63, 15.994075),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -9.67e-06, -6.17e-08, -2.33e-10, 2.92e-14),
}  # fmt: skip


def rows(d4, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (136.29, 1.64, 1.804),  # 1
        (12.62, 5.95, None),
        (18.86, 3.28, 1.78472),
        (29.62, d4, None),
        (88.19, 2.9, 1.58313),  # 5
        (-24.77, 0.25, None),
        (18.49, 5.04, 1.6393),
        (-13.46, 1.89, 1.8061),
        (36.27, 1.39, None),
        (20.69, 1.13, None),  # 10
        (20.8, 3.32, 1.62299),
        (-19.82, 1.26, 1.80518),
        (19.92, 1.01, None),
        (111.24, 2.9, 1.64769),
        (-17.72, d15, None),  # 15
        (130.36, 3.15, 1.80518),
        (-55.73, 4.05, None),
        (-13.96, 1.51, 1.7725),
        (-81.13, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-10")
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
