"""Zoom lens for a digital still camera, 5.298-15.93 mm, f/2.71-4.81, table 29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (18.812, 3.887, 1.0, 2.519391),
    2: (7.387, 8.784, 1.0, 2.518395),
    3: (0.8, 17.273, 1.0, 2.516387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.337747, -2.55648e-05, -2.51707e-06, 1.26933e-07, -3.17465e-09),
    8: (-0.141801, -0.000119954, 3.34983e-06, -5.87463e-07, 2.64426e-08),
    13: (0.0, -0.000359554, -1.02563e-05, -1.19869e-06, 5.88132e-08),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (23.89, 1.2, 1.66549),  # 1
        (6.39, 2.477, None),
        (INF, 1.15, 1.755),
        (18.112, 2.512, None),
        (15.39, 2.146, 1.74077),  # 5
        (62.385, d6, None),
        (INF, 1.5, None),
        (7.999, 2.2, 1.66549),
        (INF, 0.777, None),
        (10.599, 2.2, 1.6968),  # 10
        (78.018, 0.98, 1.80518),
        (5.699, 0.959, None),
        (24.202, 2.0, 1.60602),
        (-63.985, d14, None),
        (21.761, 1.9, 1.6968),  # 15
        (-20.418, 0.6, 1.69895),
        (-72.103, d17, None),
        (INF, 2.22, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-29")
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
