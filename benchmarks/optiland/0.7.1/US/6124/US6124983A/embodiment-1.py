"""Zoom lens, 12 elements, 8.92 to 26.74 mm, f/2.86 to 3.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (1.0, 13.13, 5.65, 0.0, 4.090181),
    2: (12.09, 2.04, 2.69, 2.96, 4.101238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.0612322, -9.435711e-05, -1.34965e-06, 2.332748e-08, -2.481641e-10),
    19: (-0.2569009, -8.012595e-05, 2.873836e-07, -1.251052e-08, 1.402755e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (68.445, 1.5, 1.84665),  # 1
        (28.354, 5.08, 1.71299),
        (-1096.83, 0.1, None),
        (26.856, 3.35, 1.816),
        (81.531, d5, None),  # 5
        (267.108, 1.0, 1.834),
        (8.388, 3.64, None),
        (-21.711, 1.0, 1.5168),
        (9.626, 3.03, 1.84665),
        (39.06, d10, None),  # 10
        (INF, 1.68, None),
        (10.7411, 2.3, 1.8061),
        (-43.694, 1.2, None),
        (-105.268, 0.7, 1.76182),
        (11.86, d15, None),  # 15
        (19.767, 0.7, 1.84665),
        (10.096, 2.96, 1.64),
        (-154.464, 1.89, None),
        (27.933, 2.12, 1.5938),
        (-31.241, d20, None),  # 20
        (INF, 13.9, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124983A/embodiment-1")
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
out["fg2"] = None  # this program cannot calculate it
out["fg3"] = None  # this program cannot calculate it
out["fg4"] = None  # this program cannot calculate it
print(json.dumps(out))
