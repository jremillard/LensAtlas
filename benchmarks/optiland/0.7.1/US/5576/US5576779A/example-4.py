"""Zoom lens, 9 elements, 36.2 to 67.9 mm, f/3.7 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (6.41, 8.84, 9.930363),
    2: (1.52, 2.31, 37.00819),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -1.04e-05, -1.44e-05, 5.8e-07, -1.93e-07, 3.8e-09, 2.39e-10, 3.3e-11, -4.74e-12),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-41.97, 1.1, 1.6968),  # 1
        (33.05, 0.1, None),
        (19.72, 2.4, 1.68893),
        (36.35, d4, None),
        (21.83, 3.67, 1.6228),  # 5
        (-39.04, 0.15, None),
        (12.8, 2.09, 1.57135),
        (27.43, 0.91, None),
        (-40.62, 2.59, 1.84666),
        (13.85, 0.78, None),  # 10
        (21.04, 2.5, 1.68893),
        (-23.56, 1.2, None),
        (INF, d13, None),
        (-27.74, 2.87, 1.76182),
        (-12.5, 1.44, None),  # 15
        (-11.38, 1.0, 1.834),
        (-37.44, 2.8, None),
        (-13.28, 1.2, 1.60311),
        (-22.7, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576779A/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
