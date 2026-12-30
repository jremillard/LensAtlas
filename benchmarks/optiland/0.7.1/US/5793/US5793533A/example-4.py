"""Zoom lens, 9 elements, 39.3 to 111 mm, f/4 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.08, 14.31, 10.61),
    2: (9.7, 7.69, 27.97),
    3: (14.66, 2.74, 58.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 6.30085e-05, -5.16754e-08, 1.05593e-09, 0.0),
    13: (1.0, 5.60058e-05, 1.59977e-07, -3.5042e-09, 8.30418e-11),
    14: (0.0, -2.12586e-05, 9.63554e-08, -8.2429e-09, 7.54321e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-33.076, 1.4, 1.84666),  # 1
        (-45.193, 0.1, None),
        (32.691, 3.34, 1.48749),
        (-63.583, d4, None),
        (-16.647, 1.4, 1.72),  # 5
        (16.647, 1.82, 1.80518),
        (38.823, 0.2, None),
        (19.883, 1.4, 1.69895),
        (9.694, 3.25, 1.62374),
        (-132.152, 0.33, None),  # 10
        (53.188, 2.93, 1.58913),
        (-17.646, d12, None),
        (-78.828, 3.0, 1.58547),
        (-23.942, 3.02, None),
        (-10.89, 1.5, 1.7725),  # 15
        (-118.042, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793533A/example-4")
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
