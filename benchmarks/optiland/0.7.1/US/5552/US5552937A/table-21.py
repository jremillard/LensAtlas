"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.7 mm, f/2.067 to 3.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (13.301, 0.6, 2.920994),
    2: (3.091, 5.031, 2.92683),
    3: (1.482, 7.056, 2.937195),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0003895, 1.316e-06, -5.517e-08, 9.98e-10),
    8: (0.0, -0.0008516, -7.125e-07, -6.206e-06, 1.937e-07),
    9: (0.0, -3.907e-05, -1.1e-06, -6.2e-06, 2.532e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (37.045, 1.0, 1.66547),  # 1
        (5.7, 1.42, None),
        (15.012, 0.8, 1.7725),
        (4.887, 1.65, None),
        (6.918, 2.0, 1.80518),  # 5
        (12.616, d6, None),
        (INF, 1.0, None),
        (6.33, 2.5, 1.60602),
        (-14.092, 0.1, None),
        (12.616, 2.2, 1.58913),  # 10
        (-12.616, 0.6, 1.7552),
        (4.688, 0.36, None),
        (10.181, 1.8, 1.58144),
        (-10.181, d14, None),
        (INF, 4.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552937A/table-21")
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
