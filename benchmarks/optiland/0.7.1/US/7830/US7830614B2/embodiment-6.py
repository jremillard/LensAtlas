"""Zoom lens, 7 elements, 5.1 to 19.7 mm, f/2.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (17.37, 3.79, 2.55, 0.5926),
    2: (8.57, 8.64, 1.99, 0.586672),
    3: (2.15, 19.52, 1.4, 0.560542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012271, 4.9395e-05, -6.2497e-07, 0.0),
    4: (-1.0, -0.0013508, 5.1684e-05, -7.9935e-07, 4.0661e-10),
    7: (-1.0, -1.0773e-05, 8.5317e-06, -1.0729e-06, 0.0),
    8: (-1.0, 0.00014803, 1.2663e-05, -1.6805e-06, 0.0),
    12: (-1.0, -1.9371e-05, 4.367e-05, -1.864e-06, 3.7838e-08),
    13: (-1.0, 0.00012726, 3.0702e-05, -1.0506e-06, 1.8519e-08),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (37.577, 0.7, 1.7725),  # 1
        (6.955, 3.05, None),
        (92.459, 0.8, 1.54358),
        (25.183, 0.1, None),
        (16.569, 1.4, 1.92286),  # 5
        (35.468, d6, None),
        (6.225, 2.17, 1.525),
        (-15.76, 0.1, None),
        (6.469, 1.7, 1.7725),
        (-14.444, 1.0, 1.8061),  # 10
        (3.558, d11, None),
        (28.764, 2.0, 1.54358),
        (-13.721, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7830614B2/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
