"""Zoom lens, 8 elements, 7.73 to 19.65 mm, f/2.59 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 8.88, 1.160296),
    2: (5.233, 2.05, 3.161, 1.159988),
    3: (8.74, 0.804, 0.9, 1.159786),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00078146, -4.2378e-05, -6.8941e-06),
    15: (0.0, 0.00021788, 0.00021953, -0.00015642),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.9248, 0.8977, 1.84666),  # 1
        (9.5685, 0.17, None),
        (9.8366, 3.6, 1.6968),
        (56.9294, d4, None),
        (-99.7376, 0.7, 1.6968),  # 5
        (6.6025, 1.0326, None),
        (626.0198, 0.8, 1.617),
        (17.1099, d8, None),
        (9.3804, 1.4983, 1.84666),
        (13.3334, d10, None),  # 10
        (INF, 0.77, None),
        (4.1537, 2.2702, 1.72),
        (113.1031, 0.2724, None),
        (5.4183, 0.5719, 1.80518),
        (2.521, 0.4401, None),  # 15
        (3.5815, 1.4942, 1.6935),
        (5.3748, 2.0539, None),
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),  # 20
        (INF, 0.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315438A/example-9")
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
