"""Viewfinder with real image. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    24: (0.0, -0.00084555, 3.0826e-05, -3.5788e-07),
    29: (0.0, -0.00010715, -3.3418e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.335, 1.2, 1.80518),  # 1
    (9.757, 0.44, None),
    (11.554, 3.1, 1.60311),
    (-66.121, 0.7, None),
    (INF, 0.8, 1.83481),  # 5
    (4.806, 1.69, None),
    (-25.898, 0.8, 1.6968),
    (7.983, 0.1, None),
    (7.247, 1.7, 1.84666),
    (INF, 10.03, None),  # 10
    (5.953, 1.3, 1.7725),
    (INF, 1.23, None),
    (-7.328, 0.8, 1.78472),
    (7.328, 0.31, None),
    (-170.0, 1.3, 1.72916),  # 15
    (-7.672, 0.1, None),
    (13.219, 1.5, 1.72916),
    (-10.101, 1.0, None),
    (INF, 5.0, 1.51633),
    (INF, 0.8, None),  # 20
    (-8.154, 1.0, 1.83481),
    (10.212, 3.19, None),
    (47.85, 4.0, 1.84666),
    (-10.239, 1.04, None),
    (INF, 1.0, 1.51633),  # 25
    (INF, 1.43, None),
    (INF, 23.0, 1.49176),
    (INF, 1.8, None),
    (13.683, 2.5, 1.49176),
    (-34.096, 1.8, None),  # 30
    (INF, 1.5, 1.49176),
    (INF, 12.0, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6130714A/embodiment-2-finder")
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
out["f_40"] = focal_length(build(ROWS[20:22], first=21))
out["f_C"] = focal_length(build(ROWS[22:24], first=23))
out["f_50"] = focal_length(build(ROWS[28:30], first=29))
print(json.dumps(out))
