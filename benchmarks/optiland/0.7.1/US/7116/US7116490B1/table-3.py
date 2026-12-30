"""Zoom lens, 7 elements, 7.57 to 21.72 mm, f/3.65 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.38  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (12.72, 0.75, 0.4362255),
    2: (5.41, 4.39, 0.3212131),
    3: (1.34, 10.22, 0.1242252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.0, 0.000387023, 0.00015349, -2.72088e-05, 7.7098e-06, -1.31711e-06, 1.56713e-07, -7.72594e-09),
    9: (0.0, 0.000946907, 0.000299409, -9.07047e-05, 2.76154e-05, -4.80181e-06, 5.00281e-07, -2.15897e-08),
    13: (0.0, -0.00780694, 0.000117607, -2.22742e-05, 5.58135e-07, 0.0, 0.0, 0.0),
    14: (0.0, -0.00659119, 0.000373275, -6.81632e-05, 1.20272e-05, -1.37049e-06, 8.29029e-08, -1.99862e-09),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (15.5, 1.0, 1.72824),  # 1
        (5.495, 2.28, None),
        (-23.059, 1.0, 1.6204),
        (13.988, 0.1, None),
        (9.757, 2.16, 1.80517),  # 5
        (206.708, d6, None),
        (INF, 0.3, None),
        (5.976097, 1.94, 1.49175),
        (-21.033038, 0.1, None),
        (17.214, 1.96, 1.51426),  # 10
        (-7.582, 3.21, 1.80517),
        (148.375, 7.28, None),
        (-19.53397, 1.17, 1.52539),
        (36.672257, d14, None),
        (INF, 0.5, 1.51679),  # 15
        (INF, 0.5, None),
        (INF, 0.6, 1.51632),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116490B1/table-3")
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
