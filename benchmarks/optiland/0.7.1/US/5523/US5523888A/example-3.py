"""Zoom lens, 14 elements, 28.84 to 101.54 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d25
    1: (7.06, 1.8, 11.69, 5.176),
    2: (4.32, 9.05, 5.15, 22.85682),
    3: (0.94, 21.34, 0.66, 48.04161),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.2924, 1.535e-05, -6.564e-09, -5.435e-10),
}  # fmt: skip


def rows(d5, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-92.99, 1.3, 1.7725),  # 1
        (35.0, 1.99, None),
        (43.43, 1.2, 1.713),
        (25.1, 2.6, 1.80518),
        (67.27, d5, None),  # 5
        (33.52, 0.9, 1.84666),
        (17.95, 2.5, 1.48749),
        (89.93, 0.3, None),
        (30.32, 2.8, 1.618),
        (-52.44, d10, None),  # 10
        (INF, 1.4, None),
        (-17.76, 0.85, 1.64769),
        (-64.57, 0.88, None),
        (-106.1, 0.8, 1.48749),
        (35.88, 2.68, 1.84666),  # 15
        (-45.76, 4.77, None),
        (40.58, 1.1, 1.84666),
        (13.46, 5.6, 1.58313),
        (-22.39, d19, None),
        (-45.76, 3.6, 1.84666),  # 20
        (-18.79, 0.15, None),
        (-23.35, 1.3, 1.8061),
        (-512.49, 5.03, None),
        (-16.73, 1.5, 1.7859),
        (-86.24, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-3")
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
