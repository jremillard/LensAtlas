"""Viewfinder with a mirrored-in frame. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.0001649, 0.0),
    3: (0.0, 0.0001977, 0.0),
    6: (0.0, 0.0005282, 1.106e-05),
    8: (0.0, 0.0003089, -9.56e-07),
    11: (0.0, -4.724e-05, 0.0),
    16: (0.0, 7.604e-06, 1.245e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.13, 1.5, 1.49176),  # 1
    (8.5, 8.11, None),
    (8.56, 2.8, 1.49176),
    (-9.5, 0.2, None),
    (-10.6, 1.5, 1.58547),  # 5
    (-24.35, 21.33, None),
    (11.11, 3.33, 1.49176),
    (-48.32, 9.23, None),
    (INF, 21.7, 1.49176),
    (INF, 0.2, None),  # 10
    (20.39, 2.5, 1.49176),
    (30.03, 9.0, None),
    (INF, 0.5, 1.51633),
    (INF, 0.5, None),
    (55.14, 2.6, 1.49176),  # 15
    (-24.4, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6091545A/embodiment-2")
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
out["f_eyepiece"] = focal_length(build(ROWS[10:16], first=11))
out["diopter"] = None  # this program cannot calculate it
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
