"""Zoom lens, 17 elements, 7.1 to 13.7 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d16, d17, d29
    1: (17.0, 2.9, 33.7),
    2: (9.0, 1.1, 40.8),
    3: (1.0, 0.5, 52.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 4.36e-05, -8.08e-08, 9.94e-11, -3.9e-14, -6.99e-17, 8.97e-20, 2.52e-23),
    4: (0.0, 4.07e-05, -3.81e-08, -2.68e-10, 8.78e-14, 7.09e-16, 9.78e-19, -3.04e-21),
    25: (0.0, -1.58e-05, 3.26e-07, -7.53e-09, 9.61e-12, 0.0, 0.0, 0.0),
    26: (0.0, 6.91e-05, 2.15e-07, -9.21e-09, 7.32e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d16, d17, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (42.11, 4.0, 1.7859),  # 1
        (26.28, 6.9, None),
        (73.84, 4.0, 1.6935),
        (23.46, 13.0, None),
        (58.97, 2.7, 1.883),  # 5
        (16.18, 9.3, None),
        (-26.89, 2.0, 1.497),
        (27.47, 0.2, None),
        (22.93, 9.2, 1.50636),
        (-27.19, 0.2, None),  # 10
        (124.07, 6.1, 1.61307),
        (-16.1, 1.3, 1.9054),
        (-46.5, 5.1, None),
        (-31.85, 1.2, 1.71943),
        (23.01, 2.4, 1.86085),  # 15
        (660.84, d16, None),
        (INF, d17, None),
        (13.54, 4.4, 1.51742),
        (41.17, 1.0, 1.883),
        (9.38, 5.2, 1.62004),  # 20
        (-604.56, 0.2, None),
        (30.77, 4.0, 1.497),
        (-16.1, 1.1, 1.717),
        (102.86, 0.2, None),
        (22.11, 4.4, 1.497),  # 25
        (-19.09, 0.2, None),
        (-22.22, 1.1, 1.883),
        (21.37, 5.8, 1.48749),
        (-13.75, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7280284B2/example-2")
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
