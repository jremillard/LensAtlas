"""Zoom lens, 5 elements, 4.5 to 12.8 mm, f/3.0 to 6.0. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.23  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (7.87, 1.4, 2.73),
    2: (3.148, 6.57, 1.607),
    3: (1.4, 9.596, 1.002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00119, -6.14e-05, 3.29e-06, -6.94e-08),
    3: (0.0, 0.000327, -0.000111, 1.23e-05, -4.6e-07),
    5: (0.0, -0.000289, -0.000287, 0.000183, -4.89e-05),
    7: (0.0, 0.0122, 0.00127, 0.000615, -5.32e-05),
    8: (0.0, 0.00113, -0.00027, 2.04e-05, 6.32e-08),
    9: (0.0, 0.00508, -0.000217, -5.6e-06, 1.58e-06),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-8.949, 0.8, 1.53048),  # 1
        (5.617, 2.017, 1.5834),
        (21.591, d3, None),
        (INF, 0.1, None),
        (3.15, 2.192, 1.85),  # 5
        (-6.648, 0.807, 1.84666),
        (3.698, d7, None),
        (-23.875, 1.589, 1.5834),
        (-4.277, d9, None),
        (INF, 0.5, 1.5168),  # 10
        (INF, 0.5, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869134B2/example-8")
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
