"""Zoom lens, 8 elements, 2.5 to 8 mm, f/1.29 to 1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d6, d7, d11, d15, d17, d19
    1: (28.78, 8.64, 0.5, 2.2, 2.92, 1.12192),
    2: (9.73, 5.81, 0.51, 3.36, 4.59, 1.0706),
    3: (1.88, 1.7, 0.98, 4.1, 7.48, 1.1243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.05652, 8.64783e-06, -6.72559e-09, 0.0, 0.0),
    2: (-0.203156, -2.12998e-05, 0.0, 0.0, 0.0),
    8: (-2.77376, -4.74001e-05, -2.2448e-06, 2.51231e-10, -1.92669e-10),
    9: (0.0, -3.2462e-05, -2.04908e-06, -4.88872e-10, 0.0),
}  # fmt: skip


def rows(d6, d7, d11, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (225.791, 1.6, 1.85135),  # 1
        (9.611, 7.07, None),
        (-52.9, 0.9, 1.8061),
        (34.341, 1.0, None),
        (32.005, 2.14, 2.10205),  # 5
        (847.476, d6, None),
        (INF, d7, None),
        (14.624, 2.35, 1.85135),
        (31.13, 0.15, None),
        (13.14, 3.65, 1.59282),  # 10
        (-39.402, d11, None),
        (13.37, 1.81, 1.883),
        (46.167, 0.2, None),
        (17.065, 0.6, 1.95906),
        (5.721, d15, None),  # 15
        (12.494, 1.91, 1.757),
        (-149.845, d17, None),
        (INF, 2.0, 1.52),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928794B2/table-4")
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
