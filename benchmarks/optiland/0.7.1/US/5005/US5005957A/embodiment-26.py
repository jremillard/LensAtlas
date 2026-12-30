"""Rigid endoscope with relay lenses and eyepiece, 17 elements. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.0, 0.0070425, -7.7432e-05, 1.4068e-09, -8.7328e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.3185, 1.0, 1.78471),  # 1
    (1.9, 0.9, None),
    (INF, 6.7, 1.8061),
    (INF, 8.2, 1.8061),
    (-7.0109, 2.0, None),  # 5
    (11.8936, 5.0, 1.51633),
    (-5.7154, 1.5, 1.84666),
    (-28.9737, 3.0, None),
    (21.471, 5.0, 1.5168),
    (INF, 13.0, 1.5168),  # 10
    (-98.0103, 44.0004, None),
    (42.4824, 4.511, 1.51633),
    (-15.1077, 2.0, 1.7495),
    (-32.6979, 25.62, None),
    (INF, 25.62, None),  # 15
    (32.6979, 2.0, 1.7495),
    (15.1077, 4.511, 1.51633),
    (-42.4824, 40.95, None),
    (53.3038, 22.3, 1.5168),
    (-53.3038, 40.95, None),  # 20
    (42.4824, 4.511, 1.51633),
    (-15.1077, 2.0, 1.7495),
    (-32.6979, 51.24, None),
    (32.6979, 2.0, 1.7495),
    (15.1077, 4.511, 1.51633),  # 25
    (-42.4824, 73.8245, None),
    (50.5778, 1.0, 1.80518),
    (15.8191, 4.5, 1.65128),
    (-21.6085, -995.0315, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5005957A/embodiment-26")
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
out["f_objective"] = focal_length(build(ROWS[0:11], first=1))
print(json.dumps(out))
