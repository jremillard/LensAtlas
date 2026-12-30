"""Magnifying endoscope objective, 10 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d8, d10, d15, d18
    1: (10.8102, 0.7889, 0.1888, 0.1134, 1.0071, 0.5262, 0.6804),
    2: (3.02383, 0.4292, 0.5485, 0.8137, 0.3068, 0.5262, 0.6804),
    3: (1.6253, 0.4292, 0.5485, 0.8137, 0.3068, 0.0782, 1.1284),
}


def rows(d5, d7, d8, d10, d15, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.3024, 1.883),  # 1
        (0.7806, 1.0011, None),
        (-4.0791, 0.2646, 1.883),
        (0.9499, 0.7257, 1.53172),
        (-1.1705, d5, None),  # 5
        (4.5575, 0.4914, 1.48749),
        (-1.4772, d7, None),
        (INF, d8, None),
        (INF, 0.2268, 1.883),
        (1.7636, d10, None),  # 10
        (1.7477, 0.756, 1.43875),
        (-2.4155, 0.0756, None),
        (2.8472, 0.8996, 1.6727),
        (-1.028, 0.2646, 1.883),
        (2.1495, d15, None),  # 15
        (1.6657, 0.9903, 1.603),
        (-1.666, 0.2646, 1.84666),
        (INF, d18, None),
        (INF, 2.1167, 1.5592),
        (INF, 0.0378, None),  # 20
        (INF, 0.2268, 1.51633),
        (INF, 0.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764437B2/example-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
