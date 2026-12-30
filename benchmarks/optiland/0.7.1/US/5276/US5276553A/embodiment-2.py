"""Zoom lens, 13 elements, 20.497 to 33.9999 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d11, d14, d23
    1: (17.3048, 3.0183, 4.0061, 9.0001, 38.5766),
    2: (5.8691, 3.0183, 8.5111, 4.4951, 45.0123),
    3: (0.9809, 3.0183, 11.9935, 1.0127, 49.987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.166e-06, 4.635e-09, -6.433e-12, 1.16e-14),
}  # fmt: skip


def rows(d6, d9, d11, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (44.314, 2.5, 1.77279),  # 1
        (19.154, 12.0, None),
        (-129.593, 2.0, 1.78797),
        (38.07, 6.0, None),
        (48.935, 3.5, 1.75692),  # 5
        (263.174, d6, None),
        (48.905, 1.2, 1.71736),
        (26.438, 5.5, 1.5186),
        (-57.804, d9, None),
        (44.322, 3.0, 1.74443),  # 10
        (288.035, d11, None),
        (-64.082, 2.0, 1.78797),
        (20.843, 3.2, 1.78472),
        (102.53, d14, None),
        (24.674, 3.0, 1.717),  # 15
        (102.662, 1.0, None),
        (172.001, 2.0, 1.79504),
        (24.356, 3.0, None),
        (-325.772, 3.5, 1.744),
        (-42.702, 0.2, None),  # 20
        (80.208, 8.0, 1.65844),
        (-19.385, 1.7, 1.86074),
        (-47.235, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5276553A/embodiment-2")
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
