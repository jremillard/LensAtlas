"""Telescope with zoom eyepiece, 8 to 20 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d13, d15
    1: (10.58, 10.7, 0.4, 18.82),
    2: (6.468, 23.83, 5.36, 4.842),
    3: (5.219, 34.311, 0.4, 0.571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -3e-05, 3e-07, -1.8e-09, 1.8e-12, 1.7e-14),
}  # fmt: skip


def rows(d7, d10, d13, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (59.2, 4.8, 1.51633),  # 1
        (-43.195, 1.8, 1.62004),
        (-158.49, 36.168, None),
        (INF, 34.0, 1.56883),
        (INF, 2.0, None),  # 5
        (INF, 30.0, 1.56883),
        (INF, d7, None),
        (-11.336, 2.8, 1.84666),
        (-7.6, 1.3, 1.51633),
        (17.179, d10, None),  # 10
        (-607.086, 1.6, 1.84666),
        (19.31, 9.72, 1.6968),
        (-19.31, d13, None),
        (26.266, 4.9, 1.49176),
        (-50.887, d15, None),  # 15
        (17.494, 2.5, 1.51633),
        (31.3, 14.9, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6229653B1/embodiment-3")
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
out["f_objective"] = focal_length(build(table[0:3], first=1))
out["f_eyepiece_1"] = focal_length(build(table[7:17], first=8))
table = rows(*POSITIONS[2])
out["f_eyepiece_2"] = focal_length(build(table[7:17], first=8))
table = rows(*POSITIONS[3])
out["f_eyepiece_3"] = focal_length(build(table[7:17], first=8))
print(json.dumps(out))
