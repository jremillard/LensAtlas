"""Zoom lens, 4 elements, 36.1 to 101.51 mm, f/4.1 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d9
    1: (9.61, 17.57, 3.88, 7.05874),
    2: (9.55, 7.79, 3.98, 33.40744),
    3: (9.03, 2.81, 4.17, 69.10583),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.51e-05, -4.22e-07, -3.92e-09, -4.74e-12),
    4: (0.0, 1.95e-05, -9.05e-09, 0.0, 0.0),
    7: (0.0, -3.43e-05, 1.71e-08, -4.62e-10, -2.93e-12),
}  # fmt: skip


def rows(d2, d5, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (21.03, 1.5, 1.68893),  # 1
        (15.51, d2, None),
        (149.21, 3.0, 1.497),
        (-13.04, 1.0, None),
        (INF, d5, None),  # 5
        (-67.52, 3.3, 1.54814),
        (-23.0, d7, None),
        (-14.18, 1.7, 1.7725),
        (1945.58, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5274504A/example-5")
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
