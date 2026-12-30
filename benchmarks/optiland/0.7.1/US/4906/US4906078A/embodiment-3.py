"""Zoom viewfinder, angular magnification 0.45 to 1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (25.92, 0.5, 14.89),
    2: (13.19, 15.76, 12.36),
    3: (1.6, 29.0, 10.71),
}

ASPHERES = {  # surface: K, A6, A8, A10
    6: (0.0, -1.12e-09, -6.44e-07, 3.7e-09),
    9: (0.0, 5.48e-05, -1.87e-07, -8.1e-10),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (1160.75, 1.2, 1.49216),  # 1
        (23.21, d2, None),
        (23.38, 3.5, 1.60311),
        (-18.0, 1.0, 1.6727),
        (28.934, 0.5, None),  # 5
        (29.4, 3.0, 1.49216),
        (-20.179, d7, None),
        (27.49, 3.0, 1.49216),
        (-27.967, d9, None),
        (INF, 33.0, 1.51633),  # 10
        (INF, 0.5, None),
        (INF, 2.6, 1.49216),
        (-22.96, 0.5, None),
        (30.03, 2.8, 1.51633),
        (-15.87, 1.2, 1.60342),  # 15
        (-77.9, 15.0, None),
        (INF, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4906078A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
out["fii"] = focal_length(build(table[5:7], first=6))
out["fi_1"] = focal_length(build(table[0:9], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:9], first=1))
print(json.dumps(out))
