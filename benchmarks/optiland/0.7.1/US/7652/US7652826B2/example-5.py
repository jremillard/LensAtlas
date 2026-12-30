"""Zoom lens, 8 elements, 5.8 to 22.2 mm, f/2.91 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (16.74, 4.75, 1.0),
    2: (6.52, 4.98, 4.78),
    3: (1.5, 5.32, 11.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000602756, 3.47805e-05, -9.06023e-07, 8.5302e-09),
    2: (0.0, -0.00105771, 2.49321e-05, -5.65594e-07, -1.63882e-08),
    6: (-0.246, -0.000127449, -7.86582e-06, 1.174e-06, 0.0),
    9: (5390.316, 0.00101581, 3.65454e-05, 1.66136e-06, 7.3286e-07),
    12: (0.385, -0.00103478, -3.03171e-06, -1.20709e-05, 9.6585e-07),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-111.266, 0.7, 1.883),  # 1
        (5.909, 1.26, None),
        (10.112, 1.96, 1.84666),
        (50.504, d4, None),
        (INF, 0.0, None),  # 5
        (4.481, 2.4, 1.51633),
        (11.342, 0.5, 1.90366),
        (4.207, 2.15, 1.62263),
        (-252.084, 0.14, None),
        (9.356, 1.25, 1.497),  # 10
        (18.335, d11, None),
        (-5.905, 0.7, 1.497),
        (30.761, 0.37, None),
        (9.095, 1.0, 1.51823),
        (98.713, d15, None),  # 15
        (INF, 0.5, 1.53996),
        (INF, 0.5, None),
        (INF, 0.49, 1.51633),
        (INF, 0.58, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7652826B2/example-5")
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
