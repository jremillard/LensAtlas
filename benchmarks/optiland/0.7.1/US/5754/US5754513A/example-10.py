"""Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 5
EPD = 0.17  # no value depends on it
DISTANCE = 0.55  # of the object

POSITIONS = {  # d2, d4, d7, d8
    1: (23.9, 3.0, 1.51, 0.6),
    2: (14.51, 12.58, 1.32, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.22769, -0.0014079, -0.00018562, -2.2586e-05, -2.487e-06),
    7: (-21.22, 0.011864, -0.0032315, 0.00089784, -6.5119e-05),
}  # fmt: skip


def rows(d2, d4, d7, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, 3.0, 1.51455),  # 1
        (INF, d2, None),
        (-156.0, 1.2, 1.8292),
        (-19.5513, d4, None),
        (INF, 0.0, None),  # 5
        (2.4, 2.6, 1.69404),
        (-78.2277, d7, None),
        (INF, d8, 1.58),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754513A/example-10")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
