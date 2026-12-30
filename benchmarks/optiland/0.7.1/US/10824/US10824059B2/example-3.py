"""Projection system with a curved mirror, 9 lenses, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.14  # no value depends on it

POSITIONS = {  # d15, d17, d19, d20
    1: (8.604, 5.086, 69.827, -376.756),
    2: (8.4, 5.134, 69.983, -306.717),
    3: (8.797, 5.036, 69.684, -501.359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.2822e-05, 7.0327e-08, -8.5854e-10, 4.5881e-12, 0.0, 0.0),
    4: (0.0, 5.6369e-05, 1.66e-07, -1.6173e-09, 4.7174e-12, 0.0, 0.0),
    16: (0.0, -0.00016403, 1.1653e-06, -1.2931e-08, 0.0, 0.0, 0.0),
    17: (0.0, -0.00020601, 2.1175e-06, -9.7774e-09, 0.0, 0.0, 0.0),
    18: (-0.36623, 6.049e-05, 7.849e-07, 4.1586e-09, 2.5469e-11, -3.8495e-13, 0.0),
    19: (0.0, 6.0573e-06, -2.7606e-07, 1.4009e-09, -3.8783e-12, -1.1434e-14, 0.0),
    20: (-0.76477, 2.6087e-06, -2.1636e-09, 1.7707e-12, -9.2004e-16, 2.3075e-19, -2.2054e-23),
}  # fmt: skip


def rows(d15, d17, d19, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 22.92, 1.51633),  # 1
        (INF, 1.0, None),
        (35.0, 4.967, 1.72903),
        (-48.571, 0.15, None),
        (19.653, 4.5, 1.497),  # 5
        (-245.467, 0.1, None),
        (158.455, 1.686, 2.00069),
        (34.653, 0.1, None),
        (15.357, 5.0, 1.57099),
        (-13.107, 1.2, 2.001),  # 10
        (969.127, 6.299, None),
        (INF, 3.0, None),
        (605.915, 1.0, 2.001),
        (12.975, 3.0, 1.84666),
        (-36.8, d15, None),  # 15
        (15.167, 3.5, 1.53116),
        (27.732, d17, None),
        (-11.886, 2.0, 1.53116),
        (207.359, d19, None),
        (-31.891, d20, "mirror"),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10824059B2/example-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
