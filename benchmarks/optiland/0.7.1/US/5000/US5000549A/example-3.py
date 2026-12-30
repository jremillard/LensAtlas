"""Zoom lens, 9 elements, 37.59 to 77.61 mm, f/3.3 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d18
    1: (14.42, 10.35881),
    2: (8.37, 24.52413),
    3: (2.32, 53.76975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 3.237e-05, 3.067e-08, -1.222e-11, 6.164e-12),
    17: (0.0, 3.297e-05, 1.627e-07, -1.032e-09, 1.646e-11),
}  # fmt: skip


def rows(d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (12.78, 3.0, 1.5927),  # 1
        (13.46, 2.16, None),
        (-32.18, 1.2, 1.816),
        (43.18, 0.55, None),
        (-72.88, 0.7, 1.741),  # 5
        (50.87, 2.8, 1.69895),
        (-26.02, 1.19, None),
        (INF, 1.0, None),
        (17.54, 3.8, 1.53375),
        (-16.39, 0.0, None),  # 10
        (-16.39, 1.7, 1.84666),
        (-209.52, 4.58, None),
        (55.67, 3.0, 1.6228),
        (-26.42, d14, None),
        (-59.77, 4.5, 1.80518),  # 15
        (-20.07, 2.73, None),
        (-13.31, 1.5, 1.83481),
        (2842.11, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000549A/example-3")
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
