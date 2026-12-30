"""Zoom viewfinder, angular magnification 0.39 to 0.719. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (14.167, 1.387),
    2: (8.786, 5.348),
    3: (4.826, 10.729),
}

ASPHERES = {  # surface: K, A4, A6
    1: (137.0039, 9.793942e-07, 0.0),
    9: (-0.724112, 7.45083e-07, -1.623024e-07),
    12: (-1.12, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (166.937, 1.7, 1.585),  # 1
        (16.254, 4.65, None),
        (-35.488, 1.7, 1.491),
        (38.052, d4, None),
        (197.339, 3.95, 1.713),  # 5
        (-26.916, 0.12, None),
        (19.955, 5.35, 1.713),
        (-378.114, d8, None),
        (-42.573, 1.3, 1.491),
        (12.621, 1.6, None),  # 10
        (-34.882, 1.3, 1.491),
        (37.44, 11.8, None),
        (INF, 1.8, 1.491),
        (-24.126, 12.0, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4725130A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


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
out["f2"] = focal_length(build(table[4:8], first=5))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
