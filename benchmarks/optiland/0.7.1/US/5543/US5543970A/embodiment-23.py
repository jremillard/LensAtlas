"""Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.2 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d10, d11, d17, d19
    1: (24.748, 1.5, 5.5, 6.0, 12.794281),
    2: (13.155, 16.093, 1.842, 9.658, 12.792927),
    3: (1.0, 31.248, 4.946, 6.554, 12.793609),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -4.7415e-05, 5.1695e-08, -2.1291e-09),
    17: (0.0, 2.2493e-05, 1.1076e-07, -1.9515e-09),
}  # fmt: skip


def rows(d4, d10, d11, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (30.15, 1.4, 1.84666),  # 1
        (20.193, 1.5, None),
        (22.031, 5.0, 1.713),
        (-362.85, d4, None),
        (38.905, 1.0, 1.7725),  # 5
        (13.723, 2.4, None),
        (-23.792, 1.0, 1.713),
        (18.275, 1.6, None),
        (21.954, 1.9, 1.84666),
        (93.632, d10, None),  # 10
        (INF, d11, None),
        (25.018, 3.6, 1.7725),
        (-35.322, 4.6, None),
        (-20.882, 1.6, 1.80518),
        (18.857, 1.4, None),  # 15
        (32.428, 6.0, 1.7725),
        (-13.703, d17, None),
        (INF, 4.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-23")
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
