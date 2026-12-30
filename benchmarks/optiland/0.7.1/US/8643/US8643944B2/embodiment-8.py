"""Infrared zoom lens, 5 elements, 14.045 to 39.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10.6  # um
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d8, d10, d12
    1: (11.004, 29.092, 16.377, 1.5504, 17.993),
    2: (25.738, 14.358, 16.265, 1.662, 17.993),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-24.2387, 6.75847e-07, -1.45178e-10),
    3: (52.3315, -1.5132e-05, 1.85392e-07),
    4: (22.4166, -3.63164e-05, 1.44214e-07),
    10: (100.0693, 2.03354e-06, -1.72085e-08),
}  # fmt: skip


def rows(d2, d4, d8, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (168.1718, d2, None),
        (-120.5946, 2.0, 4.0032),
        (61.0847, d4, None),
        (33.6303, 1.5, 4.0032),  # 5
        (74.7907, 1.1002, None),
        (-142.3941, 1.5, 4.0032),
        (485.658, d8, None),
        (49.0, 3.0, 4.0032),
        (151.2012, d10, None),  # 10
        (INF, 1.0, 4.0032),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643944B2/embodiment-8")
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
