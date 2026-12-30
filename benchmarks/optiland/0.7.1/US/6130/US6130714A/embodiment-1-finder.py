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
    20: (0.0, -0.00084555, 3.0826e-05, -3.5788e-07),
    25: (0.0, -0.00010715, -3.3418e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.0, 2.2, 1.78472),  # 1
    (-167.733, 0.1, None),
    (15.328, 1.0, 1.7725),
    (5.731, 3.89, None),
    (-6.787, 1.5, 1.6516),  # 5
    (-56.816, 11.55, None),
    (11.004, 1.3, 1.755),
    (-40.098, 0.1, None),
    (8.686, 1.4, 1.6968),
    (-15.529, 0.19, None),  # 10
    (-8.663, 0.8, 1.68893),
    (6.178, 1.17, None),
    (41.44, 1.5, 1.7725),
    (-7.889, 0.8, None),
    (INF, 5.6, 1.51633),  # 15
    (INF, 0.8, None),
    (-8.154, 1.0, 1.83481),
    (10.212, 3.19, None),
    (47.85, 4.0, 1.84666),
    (-10.239, 1.03, None),  # 20
    (INF, 1.0, 1.51633),
    (INF, 1.43, None),
    (INF, 23.0, 1.49176),
    (INF, 1.8, None),
    (13.683, 2.5, 1.49176),  # 25
    (-34.096, 1.8, None),
    (INF, 1.5, 1.49176),
    (INF, 12.0, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6130714A/embodiment-1-finder")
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
out["f_40"] = focal_length(build(ROWS[16:18], first=17))
out["f_C"] = focal_length(build(ROWS[18:20], first=19))
out["f_50"] = focal_length(build(ROWS[24:26], first=25))
print(json.dumps(out))
