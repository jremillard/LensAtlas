"""Zoom lens, 11 elements, 39.33 to 101.33 mm, f/3.9 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d21
    1: (4.549, 13.701, 8.993732),
    2: (11.86, 6.39, 27.163313),
    3: (17.239, 1.01, 55.311626),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 4.4262e-05, 4.0304e-09, 2.3743e-09),
}  # fmt: skip


def rows(d5, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 1.2, 1.834),  # 1
        (37.788, 1.87, 1.56883),
        (229.215, 0.2, None),
        (24.798, 2.59, 1.58913),
        (714.876, d5, None),  # 5
        (INF, 2.2, None),
        (-14.842, 0.9, 1.72916),
        (-132.821, 1.9, None),
        (225.111, 3.37, 1.78472),
        (-18.05, 1.23, None),  # 10
        (INF, 2.22, 1.58913),
        (-22.851, 1.0, None),
        (-14.335, 1.2, 1.80518),
        (45.847, 5.25, 1.6968),
        (-14.996, d15, None),  # 15
        (-44.559, 2.63, 1.84666),
        (-24.824, 0.15, None),
        (-29.1, 1.54, 1.6968),
        (828.925, 2.95, None),
        (-32.791, 1.85, 1.6968),  # 20
        (179.33, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166828A/embodiment-2")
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
