"""Reflex viewfinder with relay lens and focusing aid on the second picture. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 36
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -5.5579e-05, 2.2107e-07, -4.2425e-09, 2.7962e-11),
    22: (0.0, -0.00015, 1.2e-06, 0.0, 0.0),
    35: (0.0, 5.6726e-05, -2.6809e-06, 3.4328e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (51.235, 4.7, 1.6968),  # 1
    (INF, 1.0, None),
    (96.193, 1.8, 1.60311),
    (16.304, 4.4, None),
    (-164.796, 1.4, 1.51633),  # 5
    (14.132, 6.02, None),
    (19.023, 2.2, 1.84666),
    (27.718, 21.8759, None),
    (INF, 14.825, None),
    (27.656, 4.48, 1.72916),  # 10
    (-20.537, 0.1, None),
    (-18.827, 0.9, 1.84666),
    (-168.916, 4.5129, None),
    (55.74, 4.0, 1.56014),
    (-20.391, 1.9405, None),  # 15
    (INF, 4.04, 1.51633),
    (INF, 4.67, 1.51633),
    (INF, 6.5, None),
    (INF, 6.6, None),
    (INF, 1.7, None),  # 20
    (14.386, 4.0, 1.49241),
    (-41.772, 5.7, None),
    (INF, 6.9, None),
    (6.058, 5.1, 1.6968),
    (-31.253, 0.91, None),  # 25
    (-4.451, 1.67, 1.5927),
    (7.853, 0.47, None),
    (17.731, 5.0, 1.6968),
    (-7.902, 6.72, None),
    (INF, 6.98, None),  # 30
    (15.345, 8.3, 1.5254),
    (INF, 6.65, 1.5254),
    (-30.082, 25.3, None),
    (27.718, 3.5, 1.49241),
    (-24.798, 15.0, None),  # 35
    (INF, 0.0, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6314242B1/embodiment-2")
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
out["f_eyepiece"] = focal_length(build(ROWS[33:35], first=34))
out["first_image"] = None  # this program cannot calculate it
print(json.dumps(out))
