"""Zoom lens, 9 elements, 6.68 to 50.4 mm, f/1.64 to 1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d20
    1: (24.813, 1.4, 8.0, 6.0, 6.551688),
    2: (12.397, 12.316, 4.321, 9.679, 6.552277),
    3: (1.0, 24.213, 7.695, 6.305, 6.551863),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -3.4219e-05, -4.0465e-07, 1.0207e-08, -1.9276e-10, 8.0767e-13),
    18: (0.0, 0.00024218, 5.406e-06, -2.0697e-07, 5.3767e-09, -4.1873e-11),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (43.879, 1.5, 1.84666),  # 1
        (26.091, 5.2, 1.6968),
        (121.731, 0.1, None),
        (30.111, 3.5, 1.713),
        (79.916, d5, None),  # 5
        (65.945, 0.9, 1.7725),
        (8.218, 3.5, None),
        (-33.994, 0.9, 1.7725),
        (17.177, 1.4, None),
        (17.32, 2.6, 1.80518),  # 10
        (319.125, d11, None),
        (INF, d12, None),
        (10.639, 5.5, 1.618),
        (146.367, 1.2, None),
        (65.452, 1.2, 1.8335),  # 15
        (14.265, 1.7, None),
        (11.056, 3.5, 1.60311),
        (-163.248, d18, None),
        (INF, 4.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-39")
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
