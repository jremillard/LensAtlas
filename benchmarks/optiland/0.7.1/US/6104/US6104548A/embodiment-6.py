"""Zoom lens, 8 elements, 5.15 to 12.39 mm, f/2 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d8, d9, d15, d17
    1: (2.89, 10.66, 5.92, 1.0, 5.027942),
    2: (12.17, 1.38, 1.8, 5.12, 5.018695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.0003828, -6.742e-07, 1.339e-07, -1.787e-08),
}  # fmt: skip


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (55.506, 1.6, 1.51633),  # 1
        (-171.365, d2, None),
        (14.53, 1.0, 1.804),
        (6.071, 2.28, None),
        (-443.467, 0.8, 1.804),  # 5
        (9.031, 0.88, None),
        (8.921, 2.1, 1.68893),
        (59.057, d8, None),
        (INF, d9, None),
        (7.139, 2.3, 1.804),  # 10
        (-42.369, 0.15, None),
        (-93.663, 2.87, 1.84666),
        (6.292, 0.72, None),
        (18.851, 2.1, 1.804),
        (-11.0, d15, None),  # 15
        (INF, 5.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6104548A/embodiment-6")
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
out["fg2"] = focal_length(build(table[2:8], first=3))
out["fg3"] = focal_length(build(table[9:15], first=10))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
