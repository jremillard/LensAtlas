"""Eyepiece for a video helmet, 23 mm, 72 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -3.9654e-05, 2.04536e-07, -7.64518e-10, 9.72685e-13),
    6: (0.0, 8.73131e-05, 2.25467e-07, -1.39884e-09, 5.92222e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.039, 13.0493, 1.493566),  # 1
    (-24.5625, 0.5, None),
    (-58.6633, 3.0, 1.594525),
    (27.6167, 1.37234, None),
    (39.7303, 9.48924, 1.493566),  # 5
    (-15.7603, 10.068, None),
    (INF, 1.0, 1.524365),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835279A/embodiment")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["height_1"] = None  # this program cannot calculate it
out["height_2"] = None  # this program cannot calculate it
out["height_3"] = None  # this program cannot calculate it
out["height_4"] = None  # this program cannot calculate it
print(json.dumps(out))
