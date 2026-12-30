"""Zoom viewfinder with a mirrored-in frame. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d8
    1: (1.5, 20.31, 14.68),
    2: (1.91, 9.06, 25.51),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -0.0003084, 2.982e-06),
    4: (0.0, -0.0004881, 2.188e-07),
    5: (0.0, -0.0002013, 0.0),
    8: (0.0, 9.833e-05, -3.877e-06),
    10: (0.0, 0.0002969, 0.0),
    13: (0.0, -0.0001085, 1.738e-07),
    18: (0.0, 1.082e-05, 2.536e-07),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 1.9, 1.49176),  # 1
        (INF, d2, None),
        (66.9, 1.5, 1.49176),
        (8.36, d4, None),
        (13.04, 2.8, 1.49176),  # 5
        (-9.62, 0.2, None),
        (-14.51, 1.5, 1.58547),
        (-45.93, d8, None),
        (11.62, 3.5, 1.49176),
        (-40.42, 9.23, None),  # 10
        (INF, 21.7, 1.49176),
        (INF, 0.2, None),
        (12.68, 2.5, 1.49176),
        (25.71, 9.0, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.5, None),
        (703.05, 2.6, 1.49176),
        (-21.96, 0.0, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6091545A/embodiment-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_eyepiece"] = focal_length(build(table[12:18], first=13))
out["diopter"] = None  # this program cannot calculate it
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
