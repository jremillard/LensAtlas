"""Zoom lens, 5 elements, 28 to 80 mm, f/5 to 9.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (36.49, 40.1),
    2: (14.605, 54.7),
    3: (1.627, 79.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3383, -7.1044e-06, 5.2999e-09, -1.4357e-10, 0.0),
    6: (0.2229, -2.3436e-05, -9.088e-08, -1.2618e-09, -1.3681e-12),
    9: (0.6353, -0.00017152, -1.0439e-06, -3.9303e-08, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (249.541, 2.0, 1.72),  # 1
        (15.693, 6.8, None),
        (26.856, 3.5, 1.80518),
        (57.289, d4, None),
        (INF, 1.0, None),  # 5
        (10.753, 9.99, 1.497),
        (-23.77, 2.0, 1.7495),
        (-112.91, 1.09, None),
        (-44.614, 2.0, 1.717),
        (104.313, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-6")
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
