"""Zoom viewfinder, angular magnification 0.45 to 0.83. Optiland 0.7.1.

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
    1: (9.3593, 0.4407),
    2: (4.8994, 3.7246),
    3: (1.6154, 8.1846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.29, 0.00015261, 3.4705e-06, 4.3596e-08, -8.9915e-09),
    8: (-0.54, 3.2964e-05, 4.7455e-07, -5.2798e-08, -5.6198e-09),
    14: (-2.4, 0.0, 0.0, -5e-10, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (23.897, 1.1, 1.53636),  # 1
        (4.475, 2.8, None),
        (5.6358, 1.7, 1.49108),
        (7.1059, d4, None),
        (10.977, 2.4, 1.49108),  # 5
        (-15.13, 1.5, None),
        (-5.0303, 1.8, 1.49108),
        (-4.742, d8, None),
        (INF, 0.7, 1.52216),
        (INF, 18.5, None),  # 10
        (INF, 0.2, None),
        (INF, 2.9, 1.49108),
        (-12.102, 20.99, None),
        (20.064, 4.8, 1.49108),
        (-29.51, 16.0, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5132838A/embodiment-2")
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
