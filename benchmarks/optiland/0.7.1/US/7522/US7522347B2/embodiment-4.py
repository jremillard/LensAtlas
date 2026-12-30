"""Zoom lens, 8 elements, 6.42 to 18.49 mm, f/1.85 to 3.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d10, d14, d18
    1: (14.8239, 1.928, 3.3786, 0.50009),
    2: (7.08722, 6.27359, 2.55161, 0.50001),
    3: (2.38201, 11.86067, 1.6, 0.49964),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-6.4093, 0.0, 1.6769e-06, -2.312e-08),
    3: (-2.4919, 0.00019423, 1.8515e-06, -3.3639e-08),
    5: (-0.9686, -3.9412e-05, 0.0, 0.0),
    6: (-70.1334, 1.1578e-05, 0.0, 0.0),
    10: (0.0, -0.0021909, 8.0659e-05, -9.4134e-06),
    11: (0.0, -0.00054322, 1.0884e-05, 0.0),
    13: (0.0, -0.00034682, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-12.4638, 0.8, 1.497),  # 1
        (13.3687, 0.4776, 1.63494),
        (27.4986, d3, None),
        (INF, 0.3, None),
        (7.4744, 1.9063, 1.83481),  # 5
        (-21.411, 0.0791, None),
        (11.1522, 1.7145, 1.816),
        (-11.6979, 0.4, 1.76182),
        (6.0, 0.1, 1.63494),
        (3.7931, d10, None),  # 10
        (-18.53, 0.5, 1.497),
        (43.8425, 2.07054, None),
        (49.7881, 1.5213, 1.83481),
        (-9.3, d14, None),
        (INF, 0.5, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522347B2/embodiment-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
