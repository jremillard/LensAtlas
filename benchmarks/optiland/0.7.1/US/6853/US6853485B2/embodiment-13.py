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
EPD = 0.072  # no value depends on it
DISTANCE = 8.6  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.771),  # 1
    (0.7, 0.8, None),
    (INF, 1.9, 1.8126),
    (INF, 0.6, 1.8126),
    (INF, 0.8, 1.8108),  # 5
    (-1.47, 2.2, None),
    (INF, 3.0, 1.8108),
    (INF, 2.85, 1.8108),
    (-4.0, 0.3, None),
    (INF, 29.5, 1.8126),  # 10
    (INF, 0.3, None),
    (7.57, 27.0, 1.8108),
    (INF, 2.0, None),
    (INF, 2.0, None),
    (7.57, 32.7, 1.8108),  # 15
    (-7.57, 0.4, None),
    (10.06, 1.5, 1.6203),
    (-2.76, 27.0, 1.8126),
    (-7.0, 2.0, None),
    (INF, 2.0, None),  # 20
    (INF, 24.0, 1.8108),
    (-7.0, 0.4, None),
    (INF, 29.5, 1.8108),
    (INF, 1.85, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-13")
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
