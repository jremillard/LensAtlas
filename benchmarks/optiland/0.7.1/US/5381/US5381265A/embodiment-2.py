"""Zoom viewfinder, angular magnification 0.42 to 0.66. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (6.3925, 10.6011),
    2: (3.34, 13.0065),
    3: (0.8696, 16.0853),
}

ASPHERES = {  # surface: K, A8, A10
    3: (-10.515, 9.9973e-07, -7.7249e-08),
    5: (-11.878, 3.1355e-09, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-15.6777, 1.2, 1.5741),  # 1
        (33.8468, d2, None),
        (13.6162, 3.6, 1.49108),
        (-9.3462, d4, None),
        (16.2139, 3.6, 1.49108),  # 5
        (-15.9508, 4.3915, None),
        (INF, 0.7, 1.52216),
        (INF, 4.5, None),
        (INF, 26.0, 1.49108),
        (-25.4, 1.0, None),  # 10
        (23.8, 2.4, 1.49108),
        (-147.8, 15.0, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381265A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^2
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
out["dioptre"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
