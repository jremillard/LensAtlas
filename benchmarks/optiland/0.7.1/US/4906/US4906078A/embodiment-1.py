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
    1: (24.353, 6.156, 16.881),
    2: (13.981, 23.118, 10.291),
    3: (5.753, 38.638, 2.999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 9.9485e-05, -2.7888e-07, 9.1165e-09, 0.0),
    10: (0.0, 3.0403e-05, 8.3713e-07, -4.7674e-08, 7.8973e-10),
    13: (0.0, -4.4249e-05, -3.6906e-07, -6.5538e-09, 0.0),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-193.9146, 1.5593, 1.49216),  # 1
        (19.5937, d2, None),
        (26.9942, 2.0006, 1.72916),
        (-70.3255, 1.2097, None),
        (-13.2007, 1.3403, 1.80518),  # 5
        (-56.3597, 1.0002, None),
        (60.6809, 3.0002, 1.49216),
        (-11.1119, d8, None),
        (188.4302, 2.4997, 1.49216),
        (-27.1673, d10, None),  # 10
        (22.627, 43.4, 1.49216),
        (-22.627, 0.2, None),
        (9.9775, 2.76, 1.49216),
        (12.332, 16.3, None),
        (INF, 0.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4906078A/embodiment-1")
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
