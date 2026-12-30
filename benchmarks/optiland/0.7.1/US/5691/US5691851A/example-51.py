"""Zoom lens, 13 elements, 24.7 to 90.98 mm, f/2.98 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18, d24
    1: (9.5, 1.8, 2.82, 10.27, 6.561068),
    2: (5.96, 4.47, 1.94, 4.11, 25.03628),
    3: (0.72, 7.08, 0.51, 1.04, 56.7817),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.522e-06, 0.0),
    15: (-14.98, 8.561e-06, 8.532e-08),
}  # fmt: skip


def rows(d4, d9, d12, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-104.26, 1.3, 1.77249),  # 1
        (19.96, 4.15, None),
        (29.74, 2.5, 1.80518),
        (79.44, d4, None),
        (37.82, 1.0, 1.80518),  # 5
        (17.82, 3.1, 1.48749),
        (-233.5, 0.2, None),
        (20.69, 3.0, 1.58312),
        (-56.63, d9, None),
        (-22.65, 1.0, 1.71999),  # 10
        (32.13, 2.5, 1.68893),
        (-58.66, d12, None),
        (INF, 1.1, None),
        (308.63, 1.8, 1.80518),
        (-47.03, 0.12, None),  # 15
        (105.42, 1.1, 1.84665),
        (20.15, 3.9, 1.48749),
        (-19.14, d18, None),
        (-71.0, 2.2, 1.80518),
        (-29.06, 0.66, None),  # 20
        (-45.05, 1.3, 1.80609),
        (298.42, 4.2, None),
        (-15.06, 1.5, 1.69679),
        (-716.5, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-51")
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
