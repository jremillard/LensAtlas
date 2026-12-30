"""Zoom condenser of an endoscope light source, 4 elements, 20 to 30 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (7.7624, 2.5524, 4.82),
    2: (1.0, 11.856, 2.28),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (-1.0, 0.030397, -4.4557e-07, -8.1291e-09, -1.1544e-10, 7.086e-14, 8.9393e-17),
    4: (-1.0, -0.085489, 0.00019031, 1.299e-06, 2.5445e-08, -1.7768e-09, -2.4388e-11),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, 21.0, 1.52307),  # 1
        (-35.806, 19.3, None),
        (21.742, 8.0, 1.52307),
        (INF, d4, None),
        (-36.6277, 5.0, 1.78472),  # 5
        (-10.9919, d6, None),
        (13.135, 5.0, 1.78472),
        (-26.6852, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5143435A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
