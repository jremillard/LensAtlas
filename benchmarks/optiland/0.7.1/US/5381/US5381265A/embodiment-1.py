"""Zoom viewfinder, angular magnification 0.38 to 0.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (8.879, 7.795),
    2: (4.268, 11.231),
    3: (0.818, 15.886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.5, 0.0, 0.0, 2.6134e-07, 0.0),
    4: (-8.12, -0.0002277, 4.2695e-06, 1.4023e-07, -2.6744e-09),
    6: (-2.23, 0.0, 0.0, -9.9216e-10, 0.0),
    9: (-1.97, 0.0, 0.0, -1e-09, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-16.348, 1.1, 1.5741),  # 1
        (45.386, d2, None),
        (13.736, 3.2, 1.49108),
        (-11.663, d4, None),
        (285.644, 3.6, 1.49108),  # 5
        (-8.528, 7.02, None),
        (INF, 0.7, 1.52216),
        (INF, 22.0, None),
        (18.5, 3.0, 1.49108),
        (-29.506, 15.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381265A/embodiment-1")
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
