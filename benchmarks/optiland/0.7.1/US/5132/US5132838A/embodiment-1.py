"""Zoom viewfinder, angular magnification 0.38 to 0.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (14.6017, 19.1186),
    2: (6.178, 24.5082),
    3: (0.8823, 32.8375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.24, -1.7697e-05, 4.5178e-06, -1.859e-07, 1.5569e-10),
    8: (-0.56, -2.0298e-05, -3.7076e-06, -3.0807e-08, 7.8467e-10),
    14: (-2.35, 0.0, 0.0, -3e-10, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (79.9325, 1.3, 1.5644),  # 1
        (5.5345, 2.1, None),
        (6.9037, 2.3, 1.49108),
        (11.351, d4, None),
        (12.6894, 2.6, 1.49108),  # 5
        (-19.0105, 1.6, None),
        (-5.2294, 2.4, 1.49108),
        (-5.0604, d8, None),
        (23.0, 3.2, 1.49108),
        (-23.0, 0.6, None),  # 10
        (INF, 0.2, None),
        (INF, 36.75, 1.56882),
        (INF, 0.5, None),
        (20.988, 3.2, 1.49108),
        (-30.012, 15.0, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5132838A/embodiment-1")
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
