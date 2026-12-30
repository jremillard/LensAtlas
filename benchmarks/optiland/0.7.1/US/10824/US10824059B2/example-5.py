"""Projection system with a curved mirror, 7 lenses, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.14  # no value depends on it

POSITIONS = {  # d11, d13, d15, d16
    1: (29.955, 9.49, 129.0, -376.756),
    2: (29.306, 9.586, 129.554, -306.271),
    3: (30.787, 9.394, 128.265, -503.064),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (0.0, 0.0, 0.00010613, 0.0, 2.3054e-07, 0.0, -9.3474e-10, 0.0, 6.8572e-12, 0.0, 0.0),
    4: (0.0, 0.0, 9.2392e-05, 0.0, 4.4605e-07, 0.0, -1.2445e-09, 0.0, 1.3931e-11, 0.0, 0.0),
    12: (0.0, 0.0, -0.00012591, 0.0, -2.0326e-07, 0.0, 4.0089e-09, 0.0, -7.0349e-12, 0.0, 0.0),
    13: (0.0, 0.0, -0.00010691, 0.0, 1.8193e-07, 0.0, 1.1177e-09, 0.0, -3.6568e-13, 0.0, 0.0),
    14: (-1.0, -0.00021271, 3.9331e-05, -1.5372e-06, 2.4381e-07, 1.4585e-08, -3.1734e-09, 5.8452e-11, 2.0366e-12, 0.0, 0.0),
    15: (0.0, -0.0002021, -1.7266e-05, 2.7738e-07, -1.1949e-07, 1.5406e-09, 8.2651e-12, -2.332e-12, -2.1941e-13, 2.0247e-14, 1.8615e-16),
    16: (-2.51308, -2.8104e-05, 3.2554e-07, -7.5845e-08, 1.9325e-09, -9.4264e-12, -1.9227e-13, 0.0, 2.804e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d13, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 22.92, 1.51633),  # 1
        (INF, 1.0, None),
        (-36185.342, 4.0, 1.53116),
        (-42.399, 0.1, None),
        (22.163, 7.0, 1.497),  # 5
        (-30.801, 1.5, 2.00069),
        (-69.549, 24.975, None),
        (INF, 3.0, None),
        (-53.215, 4.0, 1.59551),
        (-12.839, 1.0, 2.001),  # 10
        (-18.719, d11, None),
        (222.683, 4.0, 1.53116),
        (-35.444, d13, None),
        (-78.648, 2.0, 1.53116),
        (26.33, d15, None),  # 15
        (-34.762, d16, "mirror"),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10824059B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
