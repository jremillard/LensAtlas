"""Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.607, 5.930192),
    2: (5.612, 21.96588),
    3: (0.949, 43.345656),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.8287, -1.0425e-05, 9.8086e-08, 1.2854e-09, -1.9498e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.248, 2.5, 1.72825),  # 1
        (32.194, 2.2, None),
        (-16.21, 1.2, 1.80518),
        (-213.796, 1.56, None),
        (-36.513, 2.69, 1.5927),  # 5
        (-20.816, 0.15, None),
        (31.396, 3.31, 1.56873),
        (-19.463, 1.5, None),
        (INF, d9, None),
        (1585.057, 3.94, 1.54814),  # 10
        (-19.148, 0.15, None),
        (-29.681, 1.18, 1.72),
        (99.779, 5.95, None),
        (-12.743, 1.75, 1.72916),
        (-29.884, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-7")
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
