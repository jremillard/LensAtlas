"""Zoom telescope, angular magnification 5 to 10.01. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d11, d18
    1: (9.21, 11.58, 1.22, 13.0),
    2: (29.98, 2.28, 10.52, 12.2),
}

ASPHERES = {  # surface: K, A4, A6
    10: (-1.0, 0.0003059, -6.489e-07),
}  # fmt: skip


def rows(d3, d9, d11, d18):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (39.066, 4.0, 1.51633),  # 1
        (-40.857, 1.5, 1.59551),
        (783.786, d3, None),
        (INF, 34.0, 1.56883),
        (INF, 0.5, None),  # 5
        (INF, 30.0, 1.56883),
        (INF, 0.5, None),
        (12.307, 2.63, 1.497),
        (37.161, d9, None),
        (-8.0, 1.2, 1.49176),  # 10
        (47.361, d11, None),
        (-65.693, 1.94, 1.58913),
        (-17.037, 10.04, None),
        (111.047, 1.2, 1.78472),
        (11.503, 6.47, 1.60311),  # 15
        (-14.92, 0.3, None),
        (20.577, 3.5, 1.6968),
        (-43.205, d18, None),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577449B1/embodiment-1")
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
print(json.dumps(out))
