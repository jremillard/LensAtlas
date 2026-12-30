"""Macro lens for a television camera, 9 elements, 75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d18
    1: (INF, 3.749, 0.00250825),
    2: (228.53, 33.843, 0.004158023),
}


def rows(d10, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (35.371, 7.8, 1.692),  # 1
        (130.006, 0.2, None),
        (32.884, 7.8, 1.62041),
        (155.189, 2.6, 1.6134),
        (17.47, 22.8, None),  # 5
        (-16.545, 2.6, 1.60342),
        (3248.23, 8.0, 1.56907),
        (-21.273, 0.2, None),
        (157.512, 8.0, 1.6935),
        (-69.888, d10, None),  # 10
        (-50.838, 3.0, 1.6134),
        (37.091, 9.12, None),
        (467.288, 2.29, 1.64),
        (-103.52, 0.65, None),
        (85.556, 5.98, 1.64),  # 15
        (-45.369, 3.57, None),
        (INF, 55.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331465A/table-II")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
