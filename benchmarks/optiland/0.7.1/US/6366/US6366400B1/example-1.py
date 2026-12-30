"""Folded eyepiece with relay lens for a head-mounted display, field 110 degrees, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.59  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.5474e-08, -2.54026e-10, 1.33218e-13, -6.07125e-17),
    6: (0.0, 2.5474e-08, -2.54026e-10, 1.33218e-13, -6.07125e-17),
    8: (0.0, -1.72592e-05, -2.64225e-08, 1.61764e-10, -3.11702e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 16.0, None),  # 1
    (INF, 2.5, 1.516),
    (INF, 17.5, None),
    (-43.028, -17.5, "mirror"),
    (INF, 17.5, "mirror"),  # 5
    (-43.028, 9.0, 1.4914),
    (-53.926, 0.1, None),
    (186.453, 36.0, 1.8487),
    (-30.637, 2.235, None),
    (-26.44, 1.2, 1.7985),  # 10
    (50.518, 0.263, None),
    (69.066, 3.296, 1.7545),
    (-37.064, 0.1, None),
    (59.972, 2.679, 1.7545),
    (-148.94, 0.1, None),  # 15
    (29.13, 22.161, 1.4875),
    (-524.117, 0.1, None),
    (19.53, 9.081, 1.4875),
    (47.511, 0.1, None),
    (18.326, 3.586, 1.6657),  # 20
    (28.709, 5.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366400B1/example-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
