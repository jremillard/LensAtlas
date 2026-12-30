"""Whole endoscope with three relays, 13 pieces of glass or plastic, 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.073  # no value depends on it
DISTANCE = 8.6  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.771),  # 1
    (0.7, 0.8, None),
    (INF, 1.9, 1.8126),
    (INF, 0.6, 1.8126),
    (INF, 0.8, 1.8108),  # 5
    (-1.6, 2.7, None),
    (INF, 3.0, 1.8108),
    (INF, 2.85, 1.8108),
    (-4.3, 0.3, None),
    (INF, 30.6, 1.8126),  # 10
    (3.6, 1.2, 1.6203),
    (-7.16, 0.3, None),
    (10.1, 23.75, 1.8108),
    (INF, 2.0, None),
    (INF, 2.0, None),  # 15
    (7.16, 28.2, 1.8108),
    (INF, 0.4, None),
    (7.54, 28.7, 1.8108),
    (-16.0, 2.0, None),
    (INF, 2.0, None),  # 20
    (10.1, 30.0, 1.8108),
    (-7.54, 0.4, None),
    (INF, 28.2, 1.8108),
    (INF, 1.955, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-12")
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
