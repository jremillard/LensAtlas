"""Projection lens, eight elements, two groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.9896, 1.42e-05, -8.47e-08, 3.87e-10, 7.12e-13),
    2: (-0.8105889, 2.33e-05, -5.69e-09, -1.99e-09, 2.06e-11),
    14: (-748.1059, 2.68e-05, -1.04e-07, 1.76e-09, -4.39e-12),
    15: (-0.4196788, 1.26e-05, 9.62e-08, -1.61e-10, 3.23e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (58.051, 2.41, 1.5247),  # 1
    (11.667, 2.202, None),
    (21.439, 3.004, 1.806),
    (103.82, 2.701, None),
    (-21.595, 1.501, 1.6175),  # 5
    (20.408, 2.524, None),
    (30.179, 3.302, 1.6742),
    (-51.502, 6.5, None),
    (41.495, 2.383, 1.6987),
    (-40.266, 0.918, None),  # 10
    (INF, 11.36, None),
    (-19.698, 1.5, 1.8467),
    (73.743, 1.214, None),
    (153.785, 10.0, 1.5247),
    (-20.171, 0.2, None),  # 15
    (47.879, 7.871, 1.6178),
    (-34.109, 2.0, None),
    (INF, 22.0, 1.6477),
    (INF, 1.0, None),
    (INF, 0.7, 1.5184),  # 20
    (INF, 1.0, None),
    (INF, 0.7, 1.523),
    (INF, 8.012, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7742243B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
out["f1"] = focal_length(build(ROWS[0:8], first=1))
out["f2"] = focal_length(build(ROWS[8:17], first=9))
print(json.dumps(out))
