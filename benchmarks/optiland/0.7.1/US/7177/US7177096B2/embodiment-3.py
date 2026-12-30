"""Zoom lens, 5 elements, 4.40 to 13.20 mm, f/3.4 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (7.88, 5.4, 1.051717),
    2: (3.66, 7.57, 1.039556),
    3: (0.3, 12.74, 1.005011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0014832, -8.5178e-05, 1.4804e-05),
    4: (0.0, -0.00041895, -9.4808e-05, 0.0),
    9: (0.0, -0.0018419, 0.00048973, -0.0004),
    10: (0.0, 0.013482, 0.0025918, -0.0002),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (125.0, 0.6, 1.834),  # 1
        (3.352, 1.26, None),
        (12.151, 1.0, 1.84666),
        (-53.712, d4, None),
        (INF, 0.2, None),  # 5
        (3.063, 1.66, 1.65),
        (-8.125, 1.0, 1.834),
        (3.002, 0.15, None),
        (2.555, 1.4, 1.6935),
        (10.328, d10, None),  # 10
        (INF, 0.9, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7177096B2/embodiment-3")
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
