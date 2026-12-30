"""Zoom lens, 10 elements, 2.85 to 9.81 mm, f/1.26 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.14  # no value depends on it

POSITIONS = {  # d7, d8, d17
    1: (19.32, 9.2, 0.5),
    2: (7.34, 3.27, 3.49),
    3: (0.5, 0.5, 9.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.000104562, -1.53475e-06, 1.43442e-08),
    10: (0.0, 0.000202866, -1.4773e-06, 3.16029e-08),
    17: (0.0, 8.47403e-06, 8.14422e-06, -4.39089e-07),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (21.637, 0.85, 1.83481),  # 1
        (7.455, 5.11, None),
        (-69.055, 0.8, 1.43875),
        (11.891, 3.09, None),
        (-15.802, 0.8, 1.43875),  # 5
        (11.37, 3.5, 1.6134),
        (-29.824, d7, None),
        (INF, d8, None),
        (9.334, 3.5, 1.59522),
        (-25.868, 0.4, None),  # 10
        (-39.659, 0.5, 1.48749),
        (9.06, 3.5, 1.59522),
        (-20.728, 0.15, None),
        (46.948, 0.8, 1.834),
        (4.781, 5.5, 1.59522),  # 15
        (-5.898, 0.8, 1.6134),
        (-58.843, d17, None),
        (INF, 2.78, 1.51633),
        (INF, 3.4, None),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9880375B2/table-1")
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
