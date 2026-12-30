"""Zoom lens, 5 elements, 2.9 to 5.899 mm, f/2.9 to 5.9. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6, d11
    1: (9.4185, 1.05, 1.275, 0.539133),
    2: (6.366, 3.5349, 1.8426, 0.539003),
    3: (4.5862, 3.2677, 3.8896, 0.538579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.824371, 0.0068044, -0.0026708, 0.00090732, -0.00011809),
    4: (-6.91576, 0.0012531, 1.7286e-05, 1.584e-06, -8.8285e-08),
}  # fmt: skip


def rows(d2, d4, d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (19.1519, 1.1, 1.58364),  # 1
        (2.6329, d2, None),
        (5.5044, 2.25, 1.49023),
        (-8.403, d4, None),
        (20.5805, 1.65, 1.49023),  # 5
        (-22.7535, d6, None),
        (22.7163, 1.0, 1.84667),
        (2.4592, 3.0, 1.713),
        (-14.9159, 2.0, None),
        (INF, 0.55, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088169A/embodiment-3")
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
