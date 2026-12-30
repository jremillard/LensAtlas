"""Projection system with a curved mirror, 15 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.19  # no value depends on it
DISTANCE = 9.5  # of the object

POSITIONS = {  # d20, d24, d27, d29, d30
    1: (19.369, 6.22, 16.086, 114.0, -501.0),
    2: (19.836, 4.0, 17.633, 114.205, -410.608),
    3: (19.135, 8.423, 14.5, 113.617, -666.363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (3.8417, -0.00029555, 1.772e-06, -5.4969e-09, 0.0, 0.0, 0.0),
    12: (-1.2392, -0.00024315, 2.0834e-06, -8.7043e-09, 1.2324e-11, 0.0, 0.0),
    19: (1.0, -6.3421e-05, -2.8492e-07, 2.2387e-10, 0.0, 0.0, 0.0),
    20: (0.0, -1.4309e-05, -5.9025e-08, 1.7127e-09, 0.0, 0.0, 0.0),
    28: (-12.8176, -1.7791e-05, 3.5018e-08, -5.8774e-11, 4.5182e-14, -1.6494e-17, 0.0),
    29: (0.0, -2.6459e-05, 3.8735e-08, -6.474e-11, 6.8251e-14, -4.3252e-17, 1.2169e-20),
    30: (-0.9784, 5.6039e-08, 4.6814e-11, -5.9371e-14, 2.0499e-17, -3.633e-21, 2.5799e-25),
}  # fmt: skip


def rows(d20, d24, d27, d29, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 25.97, 1.51633),  # 1
        (INF, 0.0, None),
        (30.324, 9.2, 1.497),
        (-71.284, 0.2, None),
        (26.206, 8.0, 1.48749),  # 5
        (-334.183, 1.2, 1.80518),
        (41.952, 0.2, None),
        (21.564, 10.5, 1.51633),
        (-20.465, 1.2, 1.90366),
        (107.431, 0.4, None),  # 10
        (28.721, 1.4, 1.58913),
        (17.727, 0.3, None),
        (16.458, 4.0, 1.48749),
        (62.093, 3.825, None),
        (INF, 0.1, None),  # 15
        (24.772, 4.6, 1.80518),
        (-38.76, 1.8, 1.72),
        (31.098, 3.085, None),
        (-34.966, 1.0, 1.8061),
        (-79.856, d20, None),  # 20
        (415.184, 4.2, 1.62004),
        (-91.821, 0.2, None),
        (115.177, 5.145, 1.497),
        (-142.461, d24, None),
        (46.248, 11.5, 1.58144),  # 25
        (-81.203, 2.0, 1.80518),
        (81.203, d27, None),
        (-48.237, 2.8, 1.53116),
        (56.594, d29, None),
        (-54.61, d30, "mirror"),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9810976B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
