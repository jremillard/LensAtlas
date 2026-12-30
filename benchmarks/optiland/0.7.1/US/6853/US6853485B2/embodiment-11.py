"""Whole endoscope with three relays, 10 pieces of glass or plastic, 60 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it
DISTANCE = 12.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (INF, 4.5, 1.8126),
    (INF, 2.0, 1.7762),
    (-4.3, 0.2, None),
    (38.0, 1.5, 1.7762),  # 5
    (-14.0, 15.0, None),
    (INF, 1.6, 1.7762),
    (-14.0, 27.0, None),
    (50.0, 1.2, 1.855),
    (4.5, 3.0, 1.4985),  # 10
    (-4.7, 28.8, None),
    (INF, 2.0, 1.7762),
    (-11.0, 26.7, None),
    (INF, 2.0, 1.7762),
    (-9.9, 27.3, None),  # 15
    (-14.7, 2.0, 1.7762),
    (-8.0, 40.7, None),
    (INF, 2.0, 1.7762),
    (-20.33, 50.4, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-11")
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
