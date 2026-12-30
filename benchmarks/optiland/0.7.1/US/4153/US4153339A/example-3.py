"""Zoom lens, 10 elements, 1 to 1.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d19
    1: (0.8279, 1.539854),
    2: (0.4154, 1.718097),
    3: (0.0042, 1.984475),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.01987, 0.001091),
    18: (0.0, -0.09839, -4.902e-05),
}  # fmt: skip


def rows(d9, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (4.3842, 0.0958, 1.72342),  # 1
        (1.2118, 0.5087, None),
        (10.0526, 0.2553, 1.61293),
        (-4.0175, 0.0772, None),
        (-4.4334, 0.0833, 1.7725),  # 5
        (1.0323, 0.2002, 1.71736),
        (1.2096, 0.2483, None),
        (1.5448, 0.1931, 1.64769),
        (25.0021, d9, None),
        (3.8104, 0.1032, 1.60729),  # 10
        (-4.5371, 0.0042, None),
        (1.0844, 0.176, 1.60311),
        (2.3253, 0.2681, None),
        (1.4084, 0.2059, 1.60311),
        (-5.2219, 0.0976, None),  # 15
        (-1.2283, 0.0625, 1.80518),
        (1.1653, 0.1039, None),
        (93.5756, 0.1327, 1.70154),
        (-0.8593, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4153339A/example-3")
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
