"""Zoom viewfinder of a camera. Optiland 0.7.1.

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

POSITIONS = {  # d2, d8, d10
    1: (34.185, 1.0, 15.651),
    2: (19.304, 18.512, 13.02),
    3: (5.465, 33.87, 11.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -4.1861e-05, 2.6746e-07, -5.933e-09),
    10: (0.0, 2.1247e-05, -1.0853e-08, -2.7821e-10),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (76.447, 1.56, 1.49216),  # 1
        (18.75, d2, None),
        (18.46, 3.7, 1.51633),
        (-26.042, 1.0, None),
        (-17.15, 1.34, 1.72342),  # 5
        (46.405, 1.0, None),
        (71.4328, 3.5, 1.49216),
        (-14.034, d8, None),
        (18.569, 3.1, 1.49216),
        (-90.8889, d10, None),  # 10
        (INF, 1.0, 1.49216),
        (INF, 0.5, None),
        (INF, 37.0, 1.49216),
        (INF, 0.7, None),
        (37.703, 4.5, 1.69895),  # 15
        (-27.78, 0.5, None),
        (16.304, 5.8, 1.51633),
        (-19.11, 1.3, 1.80518),
        (26.517, 15.0, None),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4906078A/embodiment-2")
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
table = rows(*POSITIONS[1])
out["fii"] = focal_length(build(table[10:19], first=11))
out["fi_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:10], first=1))
print(json.dumps(out))
