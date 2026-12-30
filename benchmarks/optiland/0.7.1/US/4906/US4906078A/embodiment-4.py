"""Zoom viewfinder, angular magnification 0.46 to 1.17. Optiland 0.7.1.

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

POSITIONS = {  # d2, d8, d10
    1: (21.922, 13.211, 12.356),
    2: (15.395, 31.439, 0.656),
    3: (4.992, 39.497, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00011634, 0.0, 0.0, 0.0),
    10: (0.0, -1.7234e-05, 3.0064e-06, -6.4352e-08, 9.0312e-10),
    13: (0.0, -4.4249e-05, -3.6906e-07, -6.5538e-09, 0.0),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-69.42, 1.56, 1.49216),  # 1
        (15.693, d2, None),
        (22.782, 2.0, 1.72916),
        (-35.678, 1.21, None),
        (-11.979, 1.34, 1.80518),  # 5
        (-50.276, 1.0, None),
        (-434.06, 2.9, 1.49216),
        (-9.795, d8, None),
        (-108.802, 2.5, 1.49216),
        (-21.628, d10, None),  # 10
        (22.627, 43.4, 1.49216),
        (-22.627, 0.2, None),
        (9.977, 2.76, 1.49216),
        (12.332, 16.3, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4906078A/embodiment-4")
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
out["fii"] = focal_length(build(table[10:14], first=11))
out["fi_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:10], first=1))
print(json.dumps(out))
