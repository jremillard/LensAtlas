"""Magnifying endoscope objective, 9 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d10, d14, d17
    1: (10.9302, 0.8079, 0.1911, 0.6345, 0.5763, 0.6879),
    2: (3.2103, 0.2405, 1.1258, 0.2672, 0.5763, 0.6879),
    3: (1.758, 0.2405, 1.1258, 0.2672, 0.1758, 1.0884),
}


def rows(d5, d7, d10, d14, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.3057, 1.883),  # 1
        (0.8064, 0.7644, None),
        (-9.8211, 0.2675, 1.834),
        (1.2184, 0.9019, 1.48749),
        (-1.453, d5, None),  # 5
        (2.8778, 0.6497, 1.57135),
        (-1.9766, d7, None),
        (INF, 0.2293, 1.883),
        (1.5249, 0.0413, None),
        (INF, d10, None),  # 10
        (1.5249, 0.5733, 1.58144),
        (-9.4252, 0.0764, None),
        (1.7037, 0.3057, 1.83481),
        (1.0563, d14, None),
        (1.2184, 1.093, 1.48749),  # 15
        (-1.0563, 0.2675, 1.84666),
        (-4.8651, d17, None),
        (INF, 2.1402, 1.5592),
        (INF, 0.0382, None),
        (INF, 0.2293, 1.51633),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764437B2/example-1")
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
