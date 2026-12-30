"""Projection zoom lens, 15 elements, 34.01 to 61.37 mm, f/2.02 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d14, d17, d25, d31
    1: (37.85, 22.24, 5.06, 1.5, 1.0, 7.096242),
    2: (13.91, 17.8, 8.19, 5.08, 22.68, 6.745078),
    3: (3.7, 3.72, 7.61, 15.87, 36.75, 6.320611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.549e-06, 6.345e-09, -6.794e-12, -3.129e-14, -5.614e-18),
    4: (0.0, -1.11e-05, -1.642e-09, 6.919e-12, -1.195e-13, 9.148e-17),
}  # fmt: skip


def rows(d9, d11, d14, d17, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (32.17, 7.0, 1.8118),  # 1
        (21.78, 8.64, None),
        (110.05, 2.5, 1.5852),
        (36.17, 8.88, None),
        (-35.74, 1.8, 1.489),  # 5
        (2311.56, 3.39, 1.8118),
        (-84.96, 3.02, None),
        (-192.83, 2.86, 1.732),
        (-74.43, d9, None),
        (53.94, 4.45, 1.4983),  # 10
        (675.65, d11, None),
        (52.32, 3.66, 1.8118),
        (339.26, 5.0, None),
        (INF, d14, None),
        (-2377.11, 1.5, 1.7038),  # 15
        (25.85, 5.66, 1.5181),
        (-242.66308, d17, None),
        (39.61, 7.47, 1.5181),
        (-73.31, 1.0, 1.6771),
        (30.82, 6.65, None),  # 20
        (-21.62, 1.35, 1.7249),
        (86.31, 8.35, 1.489),
        (-27.32, 0.5, None),
        (125.75, 7.61, 1.4983),
        (-40.94, d25, None),  # 25
        (81.05, 4.56, 1.8155),
        (-408.82, 1.5, None),
        (INF, 31.74, 1.5163),
        (INF, 7.5, 1.5163),
        (INF, 19.5, 1.8052),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8400720B2/example-3")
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
