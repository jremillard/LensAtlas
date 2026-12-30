"""Zoom lens, 8 elements, 26.37 to 124.19 mm, f/4.6 to 13.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 3.0, 12.87, 6.016845),
    2: (23.95, 13.38, 2.0, 57.49617),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (5.4758, -4.6748e-05, -1.1883e-06, 1.3241e-07, -3.0295e-09),
    14: (0.0, 0.00010914, 8.8794e-07, -8.9055e-09, 4.5992e-10),
    16: (0.0, -9.4592e-05, 3.2952e-07, -1.015e-09, 9.9944e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (390.681, 1.2, 1.69858),  # 1
        (18.17, 0.64, None),
        (19.052, 3.76, 1.68171),
        (-134.01, d4, None),
        (-64.714, 1.0, 1.8607),  # 5
        (20.897, 1.86, 1.847),
        (235.548, 3.57, None),
        (15.913, 2.13, 1.5595),
        (-205.847, 0.2, None),
        (INF, d10, None),  # 10
        (-17.373, 1.0, 1.847),
        (-100.585, 1.31, None),
        (63.491, 5.0, 1.51323),
        (-8.708, d14, None),
        (-11.925, 1.75, 1.70062),  # 15
        (98.355, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091901A/example-2")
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
print(json.dumps(out))
