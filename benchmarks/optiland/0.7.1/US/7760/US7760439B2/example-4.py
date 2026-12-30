"""Zoom lens, 6 elements, 4.6 to 13 mm, f/3 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (9.141, 2.58, 0.624),
    2: (3.905, 0.711, 7.729),
    3: (1.5, 5.287, 5.558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00254, -0.000171, 5.43e-06, -5.04e-08),
    2: (0.0, -0.00214, 0.000464, -3.81e-05, -5.43e-07),
    3: (0.0, -0.00359, 0.000361, -1.06e-05, -6.74e-07),
    4: (0.0, -0.00288, 0.000218, -7.21e-06, -6.53e-07),
    6: (0.0, -0.000832, -9.94e-06, -2.17e-05, 2.15e-07),
    7: (0.0, 0.00449, -0.00135, 0.000338, -3.55e-05),
    8: (0.0, 0.00136, -0.00198, 0.000665, -8.78e-05),
    9: (0.0, 0.00654, -1.89e-05, 0.000538, -4.78e-05),
    10: (0.0, 0.000219, 0.000383, -1.72e-05, -2.7e-06),
    11: (0.0, 0.000428, 0.000385, 9.31e-08, -4.19e-06),
    12: (0.0, 0.00103, -0.000223, 3.52e-05, -1.13e-06),
    13: (0.0, 0.00256, -0.000525, 5.83e-05, -1.44e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-19.573, 0.7, 1.53048),  # 1
        (3.571, 1.41, None),
        (5.935, 1.507, 1.7985),
        (10.024, d4, None),
        (INF, 0.1, None),  # 5
        (3.177, 2.319, 1.58913),
        (-7.159, 0.145, None),
        (-20.246, 0.7, 1.72009),
        (5.554, d9, None),
        (20.738, 0.7, 1.53048),  # 10
        (10.113, d11, None),
        (20.533, 2.126, 1.5834),
        (-14.849, 2.038, None),
        (INF, 0.3, 1.5168),
        (INF, 0.54, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7760439B2/example-4")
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
