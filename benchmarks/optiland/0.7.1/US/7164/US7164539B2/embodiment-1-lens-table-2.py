"""Zoom lens, 6 elements, 6.25 to 17.19 mm, f/2.9 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10
    1: (16.92, 6.48),
    2: (10.75, 9.01),
    3: (3.17, 17.56),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.3749884, 5.0159342e-05, 0.0010619328, -0.00026998621, -8.3456041e-06, 9.0602175e-06, 1.9285283e-07, -2.8113909e-07, 2.1932867e-08),
    2: (0.0817313, -0.00010580695, 0.0012426657, -0.00045354506, 1.1998946e-05, 8.2313079e-06, 3.3808902e-07, -2.0364604e-07, -1.0298839e-08),
    9: (-1.3169545, 0.0, 0.00036962868, 0.0, -5.5289783e-05, 0.0, -8.5590972e-06, 0.0, -2.9548417e-08),
    10: (-6.8409111, 0.0, 0.0037110017, 0.0, -3.6394132e-05, 0.0, -6.1539337e-06, 0.0, -2.3096338e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (93.0733, 1.1, 1.80348),  # 1
        (5.9571, 2.54, None),
        (9.0359, 2.26, 1.92286),
        (14.7655, d4, None),
        (INF, 0.5, None),  # 5
        (5.8956, 3.17, 1.717),
        (-5.8956, 0.56, 1.68893),
        (7.9636, 0.6, None),
        (6.1999, 1.6, 1.50842),
        (8.654, d10, None),  # 10
        (43.7522, 1.7, 1.50842),
        (-24.008, 3.77, None),
        (INF, 1.05, 1.5168),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7164539B2/embodiment-1-lens-table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
