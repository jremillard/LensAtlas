"""Projection system with a curved mirror, 10 lenses, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.14  # no value depends on it

POSITIONS = {  # d15, d17, d19, d20
    1: (18.194, 4.252, 113.0, -376.756),
    2: (17.835, 4.249, 113.363, -305.433),
    3: (18.556, 4.26, 112.631, -503.842),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    14: (2.33407, -4.4759e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (1.23752, -2.2674e-05, 1.0675e-07, 6.8553e-09, 0.0, 0.0, 0.0),
    16: (0.0, -4.6664e-05, 2.7283e-07, -3.5462e-09, 2.5965e-12, 0.0, 0.0),
    17: (0.0, 0.00011546, 3.4973e-07, -6.3042e-09, 1.2651e-11, 0.0, 0.0),
    18: (-89.0, 8.4106e-05, -2.006e-07, 6.7402e-10, -3.3643e-12, 0.0, 0.0),
    19: (-0.14237, -0.00012854, 4.2684e-07, -1.1337e-09, -2.2743e-13, 0.0, 0.0),
    20: (-0.80452, 3.5649e-06, -2.641e-09, 2.3227e-12, -1.4153e-15, 4.8696e-19, -6.9656e-23),
}  # fmt: skip


def rows(d15, d17, d19, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 22.92, 1.51633),  # 1
        (INF, 1.0, None),
        (826.547, 4.793, 1.92286),
        (-32.098, 0.15, None),
        (18.689, 6.0, 1.757),  # 5
        (-753.54, 1.0, 1.92286),
        (19.533, 4.0, 1.51633),
        (92.555, 1.669, None),
        (12.438, 5.0, 1.48749),
        (-20.781, 1.0, 2.001),  # 10
        (7.53, 3.5, 1.53172),
        (90.116, 0.626, None),
        (INF, 4.0, None),
        (-18.968, 2.0, 1.92286),
        (-12.388, d15, None),  # 15
        (15.653, 4.034, 1.53116),
        (84.941, d17, None),
        (-5291.749, 1.8, 1.53116),
        (17.902, d19, None),
        (-32.63, d20, "mirror"),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10824059B2/example-2")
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
