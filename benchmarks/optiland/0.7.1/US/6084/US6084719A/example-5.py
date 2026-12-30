"""Zoom projection lens, 10 elements, 24.33 to 25.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d22
    1: (4.57, 1.0, 25.880257),
    2: (1.1, 4.87, 25.729197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.989225, 3.13527e-06, -8.99513e-10, 1.2318e-12, -7.66208e-16),
}  # fmt: skip


def rows(d7, d14, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (46.5, 3.0, 1.49377),  # 1
        (28.0, 10.31, None),
        (37.538, 3.0, 1.51793),
        (27.264, 10.07, None),
        (36.106, 3.0, 1.51793),  # 5
        (24.954, 38.04, None),
        (INF, d7, None),
        (61.748, 5.33, 1.8125),
        (-5581.296, 16.25, None),
        (-52.0, 2.6, 1.80554),  # 10
        (71.667, 13.9, 1.62556),
        (-44.312, 0.1, None),
        (-1967.957, 7.23, 1.63722),
        (-75.054, d14, None),
        (85.543, 8.96, 1.7688),  # 15
        (-161.197, 4.87, None),
        (-57.59, 2.0, 1.8125),
        (380.827, 0.2, None),
        (59.5, 11.04, 1.69799),
        (-642.446, 3.0, None),  # 20
        (INF, 4.9, 1.492),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084719A/example-5")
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
print(json.dumps(out))
