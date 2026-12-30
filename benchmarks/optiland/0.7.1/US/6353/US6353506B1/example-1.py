"""Zoom lens, 11 elements, 7.52 to 21.28 mm, f/2.47 to 3.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d21, d23
    1: (1.4, 12.06, 4.587, 5.233, 1.0, 3.306813),
    2: (6.54, 6.92, 2.457, 7.363, 1.0, 3.297862),
    3: (11.68, 1.78, 1.148, 8.672, 1.0, 3.269906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.08937e-05, -1.32612e-06, 2.14674e-08, -1.7621e-10),
    12: (-6.55474, 4.66801e-05, -2.36439e-06, -7.24382e-08, 1.6126e-09),
    21: (-0.30272, 0.000244496, -2.97795e-06, 7.52791e-08, -9.97501e-10),
}  # fmt: skip


def rows(d5, d10, d11, d17, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (60.598, 1.4, 1.84666),  # 1
        (26.077, 3.13, 1.7725),
        (238.711, 0.1, None),
        (20.211, 2.28, 1.7725),
        (42.379, d5, None),  # 5
        (160.352, 1.0, 1.8061),
        (6.109, 2.91, None),
        (-13.555, 0.8, 1.60311),
        (8.21, 4.12, 1.834),
        (-25.494, d10, None),  # 10
        (INF, d11, None),
        (14.529, 1.87, 1.58913),
        (-28.49, 0.31, None),
        (8.088, 2.73, 1.62299),
        (-42.85, 0.11, None),  # 15
        (34.251, 0.8, 1.76182),
        (5.327, d17, None),
        (-9.842, 0.8, 1.69895),
        (-19.759, 0.1, None),
        (15.226, 3.63, 1.58913),  # 20
        (-12.401, d21, None),
        (INF, 3.332, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353506B1/example-1")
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
