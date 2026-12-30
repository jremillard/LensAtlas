"""Zoom lens, 7 elements, 4.7 to 13 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15
    1: (6.04, 1.34, 1.76, 0.689365),
    2: (3.32, 1.32, 4.49, 0.683762),
    3: (0.55, 2.66, 5.93, 0.667771),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.576, -0.000663222, 5.19142e-05, 3.41858e-06),
    3: (-31.443, -0.000424448, -2.32455e-07, 1.82275e-05),
    5: (32.85, -0.00219377, -7.72833e-05, 7.53132e-06),
    7: (-1.055, 0.00733888, 0.000441996, -1.81717e-05),
    9: (-10.179, 0.0450999, -0.00461578, 0.00184744),
    11: (-24.461, 0.0124411, -0.00206313, 0.000194143),
    13: (-11.947, -0.00412632, 0.000243311, -7.32948e-06),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-8.395, 0.6, 1.6779),  # 1
        (4.439, 0.98, 1.68893),
        (21.458, d3, None),
        (INF, 0.08, None),
        (13.194, 0.65, 1.497),  # 5
        (-10.912, 0.19, None),
        (2.999, 1.34, 1.7432),
        (-5.935, 0.6, 1.68893),
        (3.541, d9, None),
        (-54.527, 0.6, 1.68893),  # 10
        (6.26, d11, None),
        (30.988, 1.48, 1.68893),
        (-5.446, 1.0, None),
        (INF, 0.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-5-lens-table-10")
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
