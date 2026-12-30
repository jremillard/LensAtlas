"""Zoom projection lens, 14 elements, 15.94 to 30.9 mm, f/2.29 to 3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d11, d23, d27
    1: (25.48, 34.0, 0.4904364),
    2: (8.62, 47.3, 0.4800448),
    3: (1.07, 58.88, 0.4434698),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-91.2626, 6.66059e-05, -2.77212e-07, 2.10846e-09, -9.23095e-12, 2.10007e-14),
    18: (-64.2127, 2.2674e-05, 8.34342e-09, -5.16877e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (72.249, 2.76, 1.7433),  # 1
        (15.711, 5.95, None),
        (-44.636, 1.8, 1.7859),
        (17.034, 6.01, 1.6932),
        (-31.59, 2.84, None),  # 5
        (-13.453, 4.35, 1.7725),
        (-31.081, 0.2, None),
        (139.223, 4.13, 1.7725),
        (-26.984, 0.72, None),
        (-22.06, 2.0, 1.5168),  # 10
        (-108.067, d11, None),
        (27.284, 5.52, 1.497),
        (-97.601, 0.2, None),
        (36.614, 3.26, 1.48749),
        (143.93, 7.14, None),  # 15
        (-31.939, 1.0, 1.8042),
        (20.497, 4.96, 1.58313),
        (-157.78, 0.2, None),
        (37.261, 5.91, 1.58913),
        (-30.03, 0.46, None),  # 20
        (-195.242, 1.2, 1.8042),
        (20.056, 8.3, 1.48746),
        (-30.312, d23, None),
        (-100.0, 3.0, 1.80518),
        (-44.0, 0.63, None),  # 25
        (INF, 3.0, 1.48745),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545581B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
    return value(lens.paraxial.f2())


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
