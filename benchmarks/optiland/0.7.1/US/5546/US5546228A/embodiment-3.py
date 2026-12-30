"""Relay lens for an electronic camera behind a photographic lens, 6 elements, magnification 0.6. Optiland 0.7.1.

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
DISTANCE = -14.0  # of the object

ROWS = [  # radius, thickness, index
    (29.5, 4.0, 1.78797),  # 1
    (INF, 26.0, None),
    (-50.8, 2.0, 1.7495),
    (13.0, 7.0, None),
    (93.3, 5.0, 1.744),  # 5
    (-17.3, 38.3, None),
    (-197.0, 2.0, 1.7552),
    (20.5, 8.0, 1.6228),
    (-35.9, 0.5, None),
    (35.3, 5.0, 1.713),  # 10
    (313.5, 44.42899, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5546228A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image_distance"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
