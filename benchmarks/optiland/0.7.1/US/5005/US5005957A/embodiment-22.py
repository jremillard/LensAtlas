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

ASPHERES = {  # surface: K, A4, A6
    1: (-8.0, 0.0062003, -7.7437e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.585, 1.0, 1.78471),  # 1
    (1.904, 1.2, None),
    (INF, 6.7, 1.8061),
    (INF, 8.0, 1.8061),
    (-7.1302, 2.0, None),  # 5
    (9.1562, 5.0, 1.51633),
    (-6.0314, 1.5, 1.84666),
    (-95.7314, 3.0, None),
    (29.4333, 5.0, 1.5168),
    (INF, 13.0, 1.5168),  # 10
    (-40.9983, 44.0005, None),
    (36.5571, 4.511, 1.50657),
    (-14.7648, 2.0, 1.7495),
    (-33.5416, 25.62, None),
    (INF, 25.62, None),  # 15
    (33.5416, 2.0, 1.7495),
    (14.7648, 4.511, 1.50657),
    (-36.5571, 40.95, None),
    (54.9614, 22.3, 1.5168),
    (-54.9614, 40.95, None),  # 20
    (36.5571, 4.511, 1.50657),
    (-14.7648, 2.0, 1.7495),
    (-33.5416, 51.24, None),
    (33.5416, 2.0, 1.7495),
    (14.7648, 4.511, 1.50657),  # 25
    (-36.5571, 73.4215, None),
    (57.4059, 1.0, 1.80518),
    (16.3253, 4.5, 1.66998),
    (-21.9615, -994.4572, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5005957A/embodiment-22")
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
