"""Zoom lens, 7 elements, 21.9 to 56.3 mm, f/5.1 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (6.2, 4.401181),
    2: (0.81, 33.33237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.66841, -5.19751e-05, 4.1842e-06, 1.2019e-10, 5.92432e-11),
    4: (0.4008, 9.42627e-06, 6.48259e-06, 1.50816e-08, 6.08265e-10),
    8: (4.29571, 0.000130363, 8.02987e-07, -4.03351e-08, -5.55055e-10),
    9: (2.49034, 0.000735446, 5.06607e-07, -8.60922e-09, -1.48502e-09),
    10: (7.74971, 0.000489314, 4.32118e-07, -8.11576e-08, 1.5577e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-10.708, 1.48, 1.84665),  # 1
        (-15.135, 0.1, None),
        (16.404, 2.37, 1.58913),
        (46.546, 2.97, None),
        (INF, 1.79, 1.713),  # 5
        (-47.171, 0.1, None),
        (23.589, 2.6, 1.497),
        (-19.691, d8, None),
        (-13.589, 1.45, 1.49023),
        (-19.816, 0.1, None),  # 10
        (-148.331, 1.5, 1.80518),
        (-40.867, 3.22, None),
        (-7.363, 1.06, 1.8155),
        (-28.44, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181484B1/example-2")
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
