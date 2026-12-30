"""Zoom projection lens, 12 elements, 15.94 to 30.74 mm, f/2.29 to 3.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d7, d10, d21, d23
    1: (1.85, 24.8, 34.0, 0.5056085),
    2: (1.77, 10.63, 43.2, 0.4885602),
    3: (1.71, 0.4, 56.1, 0.4950756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.34619, 3.87052e-05, -8.90771e-08, 1.34189e-09, -8.38428e-12, 2.83667e-14),
    16: (0.517432, 2.39071e-05, 1.09808e-08, -1.41836e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d10, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (67.053, 2.0, 1.8061),  # 1
        (15.419, 5.97, None),
        (-38.444, 2.5, 1.8042),
        (400.0, 5.39, 1.80518),
        (-36.713, 2.18, None),  # 5
        (-13.559, 1.4, 1.835),
        (-24.437, d7, None),
        (194.756, 4.54, 1.59551),
        (-16.339, 1.2, 1.835),
        (-32.117, d10, None),  # 10
        (23.883, 5.86, 1.497),
        (-51.976, 2.37, None),
        (68.945, 2.0, 1.48749),
        (205.401, 2.0, None),
        (-31.476, 3.46, 1.80139),  # 15
        (-78.476, 5.43, None),
        (-113.6, 5.0, 1.56732),
        (-25.536, 0.2, None),
        (400.0, 1.4, 1.801),
        (19.137, 6.81, 1.497),  # 20
        (-39.234, d21, None),
        (INF, 3.0, 1.48736),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548379B2/table-4")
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
