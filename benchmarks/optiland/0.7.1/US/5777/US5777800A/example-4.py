"""Zoom lens, 5 elements, 39.2 to 117 mm, f/3.7 to 11.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (17.47, 8.045192),
    2: (9.14, 34.009735),
    3: (4.3, 78.970683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.91062, -5.7532e-05, -8.7331e-07, -6.7835e-09, 0.0, 0.0),
    4: (0.30423, 1.2343e-05, -5.7869e-07, -2.8616e-09, 0.0, 0.0),
    7: (-0.93419, 5.2532e-05, 2.1826e-07, -4.2841e-10, -3.7412e-11, 3.0056e-13),
    8: (0.00041989, -1.9871e-06, 3.3377e-08, -1.9432e-09, -1.2764e-11, -6.3404e-14),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.2, 1.84666),  # 1
        (78.467, 1.2, None),
        (21.135, 2.0, 1.583),
        (20.398, 5.17, None),
        (77.874, 6.0, 1.51633),  # 5
        (-14.299, d6, None),
        (-35.222, 3.4, 1.497),
        (-23.353, 4.97, None),
        (-11.039, 1.5, 1.713),
        (-39.63, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777800A/example-4")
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
