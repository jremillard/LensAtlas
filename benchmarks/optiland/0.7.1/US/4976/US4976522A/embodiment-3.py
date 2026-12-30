"""Endoscope objective with two focal lengths, 1 and 2.172 mm, field 98.1 to 41.1 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d10
    1: (2.931, 2.291),
    2: (0.966, 4.256),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, -0.02599, 0.03444),
}  # fmt: skip


def rows(d2, d10):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 0.5, 1.883),  # 1
        (1.34, d2, None),
        (INF, 0.6529, None),
        (3.4756, 0.6, 1.51633),
        (-3.7048, 0.1, None),  # 5
        (-14.6253, 0.6, 1.51633),
        (-2.526, 0.1, None),
        (23.2463, 1.5, 1.51633),
        (-1.2923, 0.5, 1.84666),
        (-2.908, d10, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976522A/embodiment-3")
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
out["image_height_1"] = None  # this program cannot calculate it
out["image_height_2"] = None  # this program cannot calculate it
print(json.dumps(out))
