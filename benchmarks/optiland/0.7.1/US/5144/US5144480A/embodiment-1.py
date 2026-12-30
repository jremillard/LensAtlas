"""Zoom viewfinder, angular magnification 0.44 to 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9
    1: (23.7681, 1.0),
    2: (9.713, 9.319),
    3: (1.3346, 23.4332),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.34, 9.5397e-06, 3.5718e-08, -2.2217e-09, -6.384e-11),
    9: (-0.5, -5.4144e-07, 1.7239e-07, 1.92e-09, -1.5859e-10),
    15: (-1.15, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (88.7854, 1.5, 1.53636),  # 1
        (7.2794, 3.5, None),
        (10.0306, 2.7, 1.72825),
        (12.8643, d4, None),
        (19.354, 4.2, 1.62374),  # 5
        (-10.5901, 1.0, 1.80518),
        (-27.4573, 2.5, None),
        (-7.8003, 2.8, 1.49108),
        (-7.1325, d9, None),
        (INF, 1.0, 1.52216),  # 10
        (INF, 27.1647, None),
        (INF, 1.0, None),
        (INF, 3.8, 1.49108),
        (-16.1, 26.0, None),
        (28.83, 3.2, 1.49108),  # 15
        (-500.0, 2.4, None),
        (40.0, 2.2, 1.49108),
        (-500.0, 15.0, None),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144480A/embodiment-1")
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
