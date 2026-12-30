"""Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d17, d21
    1: (20.8091, 27.5201, 2.8, 17.4191, 38.562635),
    2: (5.0, 12.0175, 6.6581, 9.737, 58.13158),
    3: (1.3, 1.0642, 11.898, 1.8, 91.077401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.7504e-05, 5.8015e-08, -3.6949e-10, 5.6249e-12, -3.1232e-14),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (139.516, 2.2, 1.7432),  # 1
        (27.299, 6.86, None),
        (-778.448, 1.85, 1.757),
        (45.37, 0.15, None),
        (36.008, 4.5, 1.84666),  # 5
        (126.296, d6, None),
        (96.76, 1.9, 1.48749),
        (55.209, d8, None),
        (45.96, 1.5, 1.84666),
        (21.64, 6.55, 1.713),  # 10
        (-86.478, 0.15, None),
        (24.608, 4.7, 1.48749),
        (519.023, d13, None),
        (INF, 1.1, None),
        (-101.0, 3.5, 1.80518),  # 15
        (-17.756, 1.4, 1.762),
        (39.982, d17, None),
        (100.54, 4.0, 1.53746),
        (-35.8593, 0.15, None),
        (-66.5, 1.6, 1.80518),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504626A/embodiment-3")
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
