"""Zoom lens, 5 elements, 36.16 to 101.98 mm, f/4.6 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (10.7, 1.5, 17.52, 6.829852),
    2: (10.41, 1.78, 6.72, 34.02036),
    3: (9.69, 2.5, 0.95, 70.188439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.1428e-05, -2.07199e-07, -1.80897e-09, 0.0),
    5: (0.0, 5.11587e-05, 1.7122e-07, 0.0, 0.0),
    9: (0.0, -2.85035e-05, 1.3479e-08, -1.88032e-10, -3.14063e-13),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (24.178, 1.5, 1.6968),  # 1
        (16.755, d2, None),
        (INF, 1.0, None),
        (48.333, 5.0, 1.43387),
        (-12.72, d5, None),  # 5
        (-26.023, 1.5, 1.85026),
        (-28.37, d7, None),
        (-114.508, 4.0, 1.54814),
        (-30.116, 4.64, None),
        (-17.252, 1.7, 1.7725),  # 10
        (142.249, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5365376A/example-7")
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
