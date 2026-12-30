"""Zoom lens, 10 elements, 29 to 106.1 mm, f/4.6 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d11, d15, d19
    1: (12.3789, 39.8722, 2.0, 18.2567, 38.500448),
    2: (5.0, 14.7054, 4.9906, 9.4364, 59.415191),
    3: (1.3, 1.38, 10.4578, 1.8, 87.480728),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.6135e-06, -5.8787e-09, -4.199e-12, -1.3049e-15),
    17: (0.0, 1.5037e-05, -9.2992e-10, -3.8455e-11, -7.3023e-13),
    19: (0.0, 7.2172e-07, 3.0418e-08, 6.0296e-11, 3.202e-13),
}  # fmt: skip


def rows(d4, d6, d11, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-184.4995, 2.3, 1.603),  # 1
        (29.182, 6.286, None),
        (43.3451, 4.108, 1.7555),
        (87.446, d4, None),
        (343.536, 1.9, 1.497),  # 5
        (42.7268, d6, None),
        (46.2403, 1.5, 1.84666),
        (22.9759, 5.6, 1.72916),
        (-123.2525, 0.15, None),
        (23.458, 4.73, 1.497),  # 10
        (29807.5862, d11, None),
        (INF, 1.1, None),
        (-143.8893, 3.5, 1.80518),
        (-19.5966, 1.4, 1.79952),
        (37.1362, d15, None),  # 15
        (77.2187, 4.0, 1.53996),
        (-38.0322, 0.15, None),
        (-67.8566, 1.6, 1.80518),
        (-2667.8957, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504626A/embodiment-8")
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
