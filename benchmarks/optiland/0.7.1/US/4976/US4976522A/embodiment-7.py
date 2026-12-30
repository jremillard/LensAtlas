"""Endoscope objective with two focal lengths, 1 and 1.312 mm, field 85.5 to 60.5 degrees. Optiland 0.7.1.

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

POSITIONS = {  # d3, d10
    1: (1.026, 2.205),
    2: (0.406, 2.825),
}

ASPHERES = {  # surface: K, A6
    1: (0.0, 0.019829),
}  # fmt: skip


def rows(d3, d10):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-3.0456, 0.5, 1.51633),  # 1
        (0.8074, 1.6567, None),
        (INF, d3, None),
        (6.9407, 0.65, 1.51633),
        (-4.0459, 0.1, None),  # 5
        (5.7317, 0.7, 1.51633),
        (-3.461, 0.1, None),
        (5.3424, 1.7, 1.51633),
        (-1.5, 0.5, 1.84666),
        (-3.8961, d10, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976522A/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
print(json.dumps(out))
