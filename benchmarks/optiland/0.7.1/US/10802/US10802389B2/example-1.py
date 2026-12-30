"""Projection system with a curved mirror, 10 lenses, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.14  # no value depends on it

POSITIONS = {  # d16, d18, d20, d23
    1: (14.008, 2.343, 21.139, -376.756),
    2: (13.739, 2.373, 21.31, -305.444),
    3: (14.204, 2.32, 21.898, -504.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 3.4798e-05, -7.1435e-08, 5.5192e-09, 0.0, 0.0, 0.0),
    9: (0.0, 1.0184e-05, -7.7442e-07, -2.4043e-09, 0.0, 0.0, 0.0),
    17: (0.0, -0.00015438, 5.8105e-07, -3.957e-09, 0.0, 0.0, 0.0),
    18: (0.0, 2.0444e-06, 1.6057e-06, -8.862e-09, 0.0, 0.0, 0.0),
    19: (6.23015, 0.00014603, 4.2397e-07, -3.1498e-09, 0.0, 0.0, 0.0),
    20: (0.0, -0.00014966, 2.6829e-07, -2.7439e-10, -5.0735e-12, 0.0, 0.0),
    23: (-0.57313, 6.3727e-06, -3.0433e-09, 2.7284e-12, -1.0655e-15, 1.7204e-19, 8.5761e-23),
}  # fmt: skip


def rows(d16, d18, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 22.92, 1.51633),  # 1
        (INF, 1.0, None),
        (29.122, 5.929, 1.92286),
        (-53.481, 0.15, None),
        (30.494, 7.0, 1.497),  # 5
        (-14.959, 1.0, 1.92286),
        (22.255, 0.15, None),
        (12.5, 4.491, 1.497),
        (89.379, 0.135, None),
        (13.933, 5.5, 1.48749),  # 10
        (-11.01, 1.0, 1.90043),
        (7.14, 4.5, 1.76182),
        (-67.809, 2.313, None),
        (INF, 4.0, None),
        (-18.813, 2.0, 1.8),  # 15
        (-13.423, d16, None),
        (15.914, 3.5, 1.53116),
        (-93.779, d18, None),
        (-34.888, 2.0, 1.53116),
        (18.542, d20, None),  # 20
        (INF, 48.0, None),
        (INF, 37.0, None),
        (-28.425, d23, "mirror"),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10802389B2/example-1")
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
