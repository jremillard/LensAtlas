"""Zoom lens, 5 elements, 5.92 to 11.5 mm, f/3.58 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.6, 6.76, 1.23),
    2: (3.56, 8.69, 1.22),
    3: (1.3, 11.46, 1.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.146, 0.00864879, -0.000582477, 4.16275e-05, -1.3738e-06),
    6: (-3.878, 0.00528562, -0.000313553, 3.29362e-05, -2.13641e-06),
    9: (0.0, 0.00442791, -4.55843e-05, 0.000114056, -6.29055e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (31.097, 1.2, 1.8061),  # 1
        (3.332, 1.6, None),
        (6.133, 1.7, 1.84666),
        (13.488, d4, None),
        (INF, -0.2, None),  # 5
        (4.379, 1.8, 1.7433),
        (50.0, 0.84, 1.80518),
        (4.563, 2.76, 1.48749),
        (-15.315, d9, None),
        (INF, 1.3, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-2")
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
