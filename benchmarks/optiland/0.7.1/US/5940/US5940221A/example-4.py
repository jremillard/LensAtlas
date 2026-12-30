"""Zoom lens, 11 elements, 4.146 to 56.015 mm, f/1.46 to 1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 20.525, 6.6027, 2.0092, 4.809845),
    2: (15.415, 5.81, 2.3611, 6.2506, 4.824392),
    3: (18.717, 2.508, 5.0594, 3.5524, 4.804428),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.58204e-06, 4.90455e-07, -3.25453e-07, -3.18054e-09),
    11: (0.0, -0.000120901, -5.56104e-07, 2.86555e-08, -8.21303e-10),
    12: (0.0, 0.000227026, -8.78416e-07, 4.07997e-08, -9.77749e-10),
    15: (0.0, -0.000168009, -1.13387e-06, 2.53391e-08, -8.39088e-10),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (45.927, 1.2, 1.84666),  # 1
        (23.81, 7.2, 1.60311),
        (-258.414, 0.2, None),
        (21.623, 4.2, 1.6779),
        (67.283, d5, None),  # 5
        (67.283, 0.8, 1.7725),
        (5.86, 3.4, None),
        (-9.477, 0.8, 1.66547),
        (6.763, 2.8, 1.80518),
        (291.397, d10, None),  # 10
        (9.754, 4.6, 1.60602),
        (-13.403, 0.65, None),
        (-25.81, 0.8, 1.80518),
        (25.81, d14, None),
        (17.895, 3.8, 1.60602),  # 15
        (-8.0, 0.8, 1.80518),
        (-13.0, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940221A/example-4")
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
