"""Projection system with a curved mirror, 16 lenses, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.13  # no value depends on it

POSITIONS = {  # d20, d28, d34, d35
    1: (90.17, 13.43, 109.77, -425.3),
    2: (89.04, 14.0, 110.33, -327.53),
    3: (90.74, 13.15, 109.48, -503.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, -1.08943e-06, -4.49987e-09, 5.41792e-11, -4.12492e-13, 1.98549e-15, -7.08415e-18, 1.83292e-20, -2.86725e-23, 1.94795e-26),
    4: (0.0, 1.09536e-05, -2.54022e-09, -7.64183e-11, 8.54061e-13, -5.69531e-15, 2.223e-17, -4.93143e-20, 5.72512e-23, -2.65318e-26),
    11: (2.94817, 2.13038e-05, 7.76054e-08, -3.24219e-09, 8.98774e-11, -1.33828e-12, 1.24826e-14, -6.98959e-17, 2.16117e-19, -2.78936e-22),
    12: (0.0, 5.27459e-05, 4.10977e-07, -1.06192e-08, 2.86647e-10, -4.41922e-12, 4.29846e-14, -2.51541e-16, 8.11255e-19, -1.07437e-21),
    24: (0.0, -3.25712e-05, -1.42876e-08, 3.75461e-11, -1.16833e-13, 3.18924e-16, -5.29684e-19, 6.02434e-22, -4.14099e-25, 1.17761e-28),
    25: (0.0, -4.488e-05, 2.465e-08, -4.4504e-11, 1.93936e-13, -5.26241e-16, 8.25614e-19, -7.02522e-22, 2.95125e-25, -4.70323e-29),
    29: (0.0, -2.77723e-05, 1.15403e-07, -1.90326e-10, 1.92972e-13, -1.31552e-16, 6.06802e-20, -1.80611e-23, 3.10002e-27, -2.3108e-31),
    30: (0.0, -2.98379e-05, 1.301e-07, -3.09543e-10, 4.43897e-13, -4.1126e-16, 2.47454e-19, -9.27901e-23, 1.9568e-26, -1.76337e-30),
    31: (0.0, 1.56511e-06, 2.07181e-08, -1.82484e-10, 4.14819e-13, -4.83451e-16, 3.30665e-19, -1.34478e-22, 3.01429e-26, -2.8672e-30),
    32: (0.0, 3.1963e-06, -1.70615e-08, -4.71529e-11, 1.64437e-13, -2.03802e-16, 1.36306e-19, -5.27951e-23, 1.12403e-26, -1.02474e-30),
    35: (-1.06068, -6.97223e-07, 1.69114e-09, -1.83932e-12, 1.18954e-15, -4.94278e-19, 1.32845e-22, -2.23611e-26, 2.14531e-30, -8.95792e-35),
}  # fmt: skip


def rows(d20, d28, d34, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (INF, 31.06, 1.5163),  # 1
        (INF, 0.0, None),
        (30.47, 11.461, 1.5533),
        (-55.16, 3.096, None),
        (35.82, 11.483, 1.497),  # 5
        (-36.24, 2.0, 1.90366),
        (30.13, 0.2, None),
        (19.1, 6.817, 1.497),
        (124.25, 1.592, 1.92286),
        (32.09, 0.2, None),  # 10
        (28.78, 3.399, 1.6779),
        (100.78, 4.706, None),
        (1081.87, 2.081, 1.9027),
        (26.54, 4.514, 1.86966),
        (-204.74, -0.118, None),  # 15
        (INF, 1.195, None),
        (-67.05, 1.502, 1.7725),
        (68.58, 0.226, None),
        (63.9, 5.775, 1.6398),
        (-29.94, d20, None),  # 20
        (INF, -45.0, None),
        (INF, 0.0, None),
        (INF, 45.0, None),
        (38.74, 5.776, 1.53113),
        (43.28, 0.5, None),  # 25
        (90.0, 9.436, 1.51633),
        (240.98, 4.001, 1.71736),
        (110.93, d28, None),
        (-103.05, 6.916, 1.53113),
        (69.36, 1.063, None),  # 30
        (60.24, 5.271, 1.53113),
        (54.54, 10.716, None),
        (-113.25, 3.342, 1.84666),
        (-242.53, d34, None),
        (-51.44, d35, "mirror"),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12235465B2/example-2")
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
