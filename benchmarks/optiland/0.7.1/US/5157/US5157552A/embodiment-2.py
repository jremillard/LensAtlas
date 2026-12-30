"""Reproduction lens, 10 elements, 20.5 to 22.666 mm, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 30.9025  # of the object

POSITIONS = {  # d6, d14, d20
    1: (10.0, 2.558, 36.84548),
    2: (22.625, 4.295, 22.48856),
    3: (34.91, 9.246, 5.256459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -0.00020919, -2.08e-06, -2e-08, -5.73e-10, -6.2801e-12),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (93.001, 1.0, 1.84666),  # 1
        (24.012, 1.0, None),
        (23.979, 3.2, 1.5168),
        (-46.969, 0.12, None),
        (37.889, 3.0, 1.5168),  # 5
        (-79.669, d6, None),
        (17.791, 2.527, 1.51742),
        (133.192, 0.8, None),
        (-29.953, 1.863, 1.834),
        (37.762, 2.5, None),  # 10
        (-99.235, 1.342, 1.584),
        (-43.11, 1.769, None),
        (27.858, 2.882, 1.4931),
        (-11.446, d14, None),
        (-28.599, 2.132, 1.65446),  # 15
        (-14.07, 2.8, None),
        (-14.286, 1.184, 1.717),
        (-120.538, 2.6, None),
        (-11.478, 1.421, 1.717),
        (-39.533, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5157552A/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
