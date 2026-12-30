"""Zoom lens, 12 elements, 8.8 to 50 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d21
    1: (1.0354, 17.5, 7.2151, 7.9296, 1.8),
    2: (11.3604, 7.175, 6.0712, 9.0735, 1.787207),
    3: (15.8099, 2.7255, 10.6739, 4.4708, 1.796662),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-2.11982, -4.49777e-05, 9.14945e-08, -5.38926e-09, 1.23222e-10),
    18: (13.3922, -4.18551e-05, 1.81397e-07, -7.15397e-09, 4.83427e-11),
}  # fmt: skip


def rows(d5, d10, d12, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (65.958, 0.9, 1.80518),  # 1
        (24.34, 4.8, 1.51633),
        (-57.064, 0.2, None),
        (17.374, 3.0, 1.62299),
        (48.892, d5, None),  # 5
        (28.254, 0.7, 1.72),
        (7.653, 2.8, None),
        (-10.038, 0.7, 1.6968),
        (12.536, 1.7, 1.84666),
        (-87.629, d10, None),  # 10
        (19.535, 1.8, 1.6968),
        (132.663, d12, None),
        (-133.448, 2.4, 1.6229),
        (-21.333, 0.65, None),
        (24.868, 0.95, 1.84666),  # 15
        (9.646, 3.7, 1.6968),
        (-44.06, d17, None),
        (-50.791, 1.5, 1.51633),
        (184.111, 2.0, None),
        (INF, 4.73, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
