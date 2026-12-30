"""Zoom lens, 8 elements, 5.15 to 12.12 mm, f/2 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d6, d7, d15, d17
    1: (3.18, 11.56, 5.92, 1.0, 2.283058),
    2: (13.45, 1.29, 1.55, 5.36, 2.284159),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000201, -6.716e-07, -5.13e-10, -1.396e-10),
}  # fmt: skip


def rows(d2, d6, d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (93.483, 1.6, 1.51633),  # 1
        (279.352, d2, None),
        (-202.847, 1.0, 1.804),
        (6.116, 2.09, None),
        (9.395, 1.9, 1.6727),  # 5
        (28.2, d6, None),
        (INF, d7, None),
        (26.334, 1.6, 1.83481),
        (-26.636, 0.15, None),
        (6.569, 2.3, 1.713),  # 10
        (72.494, 0.15, None),
        (-75.741, 2.87, 1.84666),
        (4.789, 0.72, None),
        (14.872, 2.1, 1.804),
        (-17.513, d15, None),  # 15
        (INF, 5.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6104548A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:2], first=1))
out["fg2"] = focal_length(build(table[2:6], first=3))
out["fg3"] = focal_length(build(table[7:15], first=8))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
