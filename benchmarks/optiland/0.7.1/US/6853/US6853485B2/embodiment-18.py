"""Whole endoscope with three relays, 26 pieces of glass or plastic, 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.074  # no value depends on it
DISTANCE = 8.6  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.771),  # 1
    (0.68, 0.8, None),
    (INF, 1.863, 1.8126),
    (INF, 0.672, 1.8126),
    (INF, 0.728, 1.8108),  # 5
    (-1.508, 2.17, None),
    (INF, 3.0, 1.8108),
    (INF, 3.75, 1.8108),
    (-4.23, 0.311, None),
    (INF, 13.7, 1.8126),  # 10
    (INF, 0.5, None),
    (INF, 13.7, 1.8126),
    (INF, 1.0, 1.8126),
    (3.483, 1.2, 1.6203),
    (-6.51, 0.308, None),  # 15
    (11.05, 1.6, 1.8108),
    (INF, 7.67, 1.8108),
    (INF, 0.5, None),
    (INF, 13.3, 1.8108),
    (INF, 2.0, None),  # 20
    (INF, 2.085, None),
    (6.83, 1.8, 1.8108),
    (INF, 13.3, 1.8108),
    (INF, 0.5, None),
    (INF, 13.3, 1.8108),  # 25
    (INF, 0.4, None),
    (7.85, 1.4, 1.8108),
    (INF, 13.3, 1.8108),
    (INF, 0.5, None),
    (INF, 13.3, 1.8108),  # 30
    (INF, 1.2, 1.8108),
    (-14.02, 2.044, None),
    (INF, 2.044, None),
    (14.02, 1.2, 1.8108),
    (INF, 13.3, 1.8108),  # 35
    (INF, 0.5, None),
    (INF, 13.3, 1.8108),
    (INF, 1.4, 1.8108),
    (-7.85, 0.4, None),
    (INF, 13.3, 1.8108),  # 40
    (INF, 0.5, None),
    (INF, 13.3, 1.8108),
    (INF, 3.573, None),  # 43
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-18")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
