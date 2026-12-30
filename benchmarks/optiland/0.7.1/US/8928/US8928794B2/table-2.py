"""Zoom lens, 8 elements, 2.5 to 8.61 mm, f/1.33 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d6, d7, d11, d14, d16, d18
    1: (26.83, 8.45, 0.93, 3.0, 2.94, 1.09884),
    2: (10.02, 5.73, 0.88, 3.48, 5.24, 1.09059),
    3: (1.88, 1.7, 1.46, 2.73, 9.44, 1.09298),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.98534, -0.000152588, -1.91812e-06, -3.93201e-08),
    9: (0.0, -5.66132e-05, -2.01336e-06, -1.8426e-08),
}  # fmt: skip


def rows(d6, d7, d11, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (34.975, 1.4, 1.883),  # 1
        (9.653, 7.96, None),
        (-36.745, 0.8, 1.62299),
        (16.123, 1.0, None),
        (18.217, 2.0, 1.95906),  # 5
        (39.536, d6, None),
        (INF, d7, None),
        (20.976, 2.35, 1.85135),
        (-159.5, 0.15, None),
        (12.833, 3.65, 1.59282),  # 10
        (-26.956, d11, None),
        (17.106, 1.2, 1.7725),
        (25.745, 0.6, 1.95906),
        (6.79, d14, None),
        (16.288, 2.2, 1.883),  # 15
        (-49.874, d16, None),
        (INF, 2.0, 1.52),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928794B2/table-2")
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
