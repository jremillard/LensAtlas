"""Zoom lens, 10 elements, 1 to 9.1 mm, f/1.85 to 2.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18
    1: (0.145, 2.942, 0.928, 1.067),
    2: (2.155, 0.932, 0.218, 1.777),
    3: (2.941, 0.145, 1.1, 0.895),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.082736, 0.0123738, 0.00175719, 0.000361262),
    17: (0.220865, -0.0410063, -0.00991149, 0.00374162),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (11.5708, 0.145, 1.84666),  # 1
        (3.5732, 0.636, 1.6516),
        (-70.9054, 0.036, None),
        (3.8962, 0.458, 1.883),
        (18.9049, d5, None),  # 5
        (18.9049, 0.073, 1.883),
        (1.4342, 0.315, None),
        (-1.515, 0.073, 1.835),
        (1.9086, 0.315, 1.92286),
        (-5.7958, d10, None),  # 10
        (INF, 0.364, None),
        (1.6403, 1.364, 1.8061),
        (-18.1133, 0.185, 1.84666),
        (1.3301, 0.091, None),
        (1.7547, 0.367, 1.48749),  # 15
        (-8.9227, d16, None),
        (1.67, 0.467, 1.48749),
        (-6.6899, d18, None),
        (INF, 0.374, 1.55671),
        (INF, 0.567, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7199941B2/table-1")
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
