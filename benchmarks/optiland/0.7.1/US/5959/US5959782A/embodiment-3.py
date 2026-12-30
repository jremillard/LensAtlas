"""Wide-field microscope eyepiece with its imaging lens, 23.17 mm, 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 4.343e-06, 3.33e-10, 5.39e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (85.7692, 10.567, 1.51633),  # 1
    (-85.0851, 3.8913, 1.62004),
    (-1903.3425, 31.774, None),
    (INF, 72.675, 1.56883),
    (INF, 2.05, None),  # 5
    (INF, 100.68, 1.56883),
    (INF, 1.5, None),
    (164.2153, 5.4696, 1.80518),
    (-141.9611, 2.0, None),
    (-71.6276, 4.6492, 1.51633),  # 10
    (74.1632, 22.9127, None),
    (INF, 11.9123, None),
    (-69.3973, 11.3834, 1.53996),
    (-31.636, 0.5, None),
    (132.5091, 16.2089, 1.60311),  # 15
    (-24.837, 4.0703, 1.76182),
    (-54.3046, 0.5, None),
    (27.3079, 10.0396, 1.7725),
    (101.1388, 17.5, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5959782A/embodiment-3")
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
out["f_eyepiece"] = focal_length(build(ROWS[7:19], first=8))
out["f_rear"] = focal_length(build(ROWS[11:19], first=12))
print(json.dumps(out))
