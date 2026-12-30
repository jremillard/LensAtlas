"""Zoom lens, 4 elements, 38 to 60 mm, f/4.4 to 7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9
    1: (11.392, 8.364718),
    2: (7.102, 19.02119),
    3: (3.688, 32.41207),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00038294, -5.1809e-08, 2.3184e-09, 2.5235e-11),
    2: (0.0, -0.00037362, 1.2697e-06, 9.8113e-09, 4.1149e-12),
    6: (0.0, 6.0112e-05, -2.0624e-07, 9.0545e-11, -4.4973e-11),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (32.156, 3.4, 1.5834),  # 1
        (11.345, 1.42, None),
        (22.877, 5.55, 1.5251),
        (-12.028, 1.0, None),
        (INF, d5, None),  # 5
        (INF, 2.75, 1.5251),
        (145.85, 7.25, None),
        (-9.727, 2.5, 1.5251),
        (-23.453, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5679946A/embodiment")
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
