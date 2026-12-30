"""Zoom lens, 4 elements, 2.876 to 5.316 mm, f/2.88 to 5.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (13.0662, 1.3312, 2.583915),
    2: (8.9158, 5.8626, 2.215757),
    3: (7.6056, 6.8048, 2.597625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.519965, 0.00076154, 2.5363e-05, 7.9919e-09, 1.73e-12),
    3: (-5.939529, 0.000728, -5.504e-06, -4.9095e-08, -2.21e-11),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (34.9297, 1.2, 1.49023),  # 1
        (2.9621, d2, None),
        (8.2617, 2.7187, 1.49023),
        (-8.0046, d4, None),
        (8.0488, 3.0, 1.62299),  # 5
        (-4.4082, 0.9375, 1.84667),
        (-39.2988, 2.0, None),
        (INF, 0.55, 1.51633),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6040949A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
