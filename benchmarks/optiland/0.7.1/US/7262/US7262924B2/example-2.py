"""Zoom lens, 5 elements, 6.59 to 18.64 mm, f/2.94 to 4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 4
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d9, d11
    1: (13.47, 8.15, 0.92, 0.997514),
    2: (3.52, 8.91, 4.79, 0.997771),
    3: (0.89, 11.7, 6.64, 0.991091),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.38931, 0.000437755, 1.92683e-06, 6.33555e-09),
    2: (-3.79455, 0.000326079, -1.97275e-06, 0.0),
    3: (-0.26761, 0.00016469, 4.35733e-06, 0.0),
    5: (0.0180938, 1.20823e-05, 2.40546e-05, 0.0),
    6: (-2.46679, -0.00336766, 0.000318762, 0.0),
    7: (1.69997, 0.00140072, 0.000256727, 0.0),
    8: (0.0, 8.51454e-05, 3.35662e-07, 0.0),
}  # fmt: skip


def rows(d3, d7, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-9.362, 0.6, 1.48749),  # 1
        (13.69, 0.35, 1.69591),
        (20.719, d3, None),
        (INF, 0.15, None),
        (5.061, 2.5, 1.762),  # 5
        (-2.375, 0.5, 1.69895),
        (7.763, d7, None),
        (10.445, 1.4, 1.7725),
        (16.994, d9, None),
        (INF, 1.0, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7262924B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
