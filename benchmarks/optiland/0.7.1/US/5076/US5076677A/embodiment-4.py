"""Zoom lens, 8 elements, 28.8 to 68.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17
    1: (42.5225, -0.35, 42.5153),
    2: (13.1557, 3.5, 55.2473),
    3: (2.3813, 7.5, 65.7174),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.133e-05, 2.057e-08, -2.132e-11, 1.642e-13),
}  # fmt: skip


def rows(d6, d16, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (278.447, 1.8, 1.77279),  # 1
        (21.561, 4.2, None),
        (42.91, 2.0, 1.50137),
        (25.753, 4.6, None),
        (33.778, 5.4, 1.68893),  # 5
        (187.609, d6, None),
        (INF, 0.75, None),
        (49.279, 3.5, 1.51835),
        (-165.377, 0.1, None),
        (28.101, 3.3, 1.48749),  # 10
        (134.273, 0.1, None),
        (22.853, 5.6, 1.48749),
        (-68.286, 7.0, 1.80384),
        (17.064, 2.3, None),
        (-326.217, 2.65, 1.57501),  # 15
        (-29.744, d16, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5076677A/embodiment-4")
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
