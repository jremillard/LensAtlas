"""Zoom lens, 9 elements, 4.4 to 12.6 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (0.744, 9.561, 5.387, 3.0, 3.611223),
    2: (6.119, 4.186, 3.034, 5.35, 3.61398),
    3: (8.642, 1.663, 1.442, 6.94, 3.615978),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.000162, -8.35e-07, 2.34e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (36.0, 1.1, 1.81263),  # 1
        (19.396, 0.72, None),
        (22.7, 4.81, 1.62555),
        (758.001, 0.2, None),
        (20.5, 3.13, 1.77621),  # 5
        (74.0, d6, None),
        (37.6, 0.78, 1.81081),
        (4.88, 2.67, None),
        (-7.26, 0.77, 1.6998),
        (10.25, 1.95, 1.85505),  # 10
        (-28.79, d11, None),
        (INF, 1.68, None),
        (13.0, 2.32, 1.59142),
        (-22.444, d14, None),
        (14.86, 0.78, 1.85505),  # 15
        (4.9, 3.8, 1.66152),
        (-12.89, d17, None),
        (INF, 4.0, 1.51872),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239920B1/embodiment-4")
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
