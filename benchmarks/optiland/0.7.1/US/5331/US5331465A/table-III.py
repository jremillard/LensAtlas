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
    1: (INF, 3.749, -0.01888216),
    2: (227.77, 33.898, -0.01752841),
}


def rows(d10, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (38.935, 7.8, 1.692),  # 1
        (187.031, 0.2, None),
        (34.32, 7.8, 1.6228),
        (100.001, 2.6, 1.6134),
        (17.641, 22.8, None),  # 5
        (-17.775, 2.6, 1.60342),
        (-620.324, 8.0, 1.56907),
        (-22.042, 0.2, None),
        (268.749, 8.0, 1.6968),
        (-61.535, d10, None),  # 10
        (-42.82, 3.0, 1.6134),
        (36.328, 9.78, None),
        (450.496, 2.29, 1.617),
        (-89.385, 0.0, None),
        (104.389, 5.98, 1.617),  # 15
        (-40.049, 11.42, None),
        (INF, 55.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331465A/table-III")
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
