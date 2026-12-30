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

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0053146, -6.1228e-05, -4.8942e-10),
    2: (0.0, 0.0061486, 3.7818e-06, 1.1647e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.0, 1.0, 1.78471),  # 1
    (1.8392, 1.2, None),
    (INF, 6.7, 1.8061),
    (INF, 8.0, 1.8061),
    (-7.13, 2.0, None),  # 5
    (9.156, 5.0, 1.51633),
    (-6.031, 1.5, 1.84666),
    (-95.731, 3.0, None),
    (29.433, 5.0, 1.51633),
    (INF, 13.0282, 1.51633),  # 10
    (-40.998, 44.0, None),
    (37.6, 4.511, 1.51009),
    (-14.983, 2.0, 1.7495),
    (-33.751, 25.62, None),
    (INF, 25.62, None),  # 15
    (33.751, 2.0, 1.7495),
    (14.983, 4.511, 1.51009),
    (-37.6, 40.95, None),
    (55.06, 22.3, 1.51633),
    (-55.06, 40.95, None),  # 20
    (37.6, 4.511, 1.51009),
    (-14.983, 2.0, 1.7495),
    (-33.751, 51.24, None),
    (33.751, 2.0, 1.7495),
    (14.983, 4.511, 1.51009),  # 25
    (-37.6, 73.0, None),
    (57.406, 1.0, 1.80518),
    (16.325, 4.5, 1.66998),
    (-21.962, -996.1661, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5005957A/embodiment-31")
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
