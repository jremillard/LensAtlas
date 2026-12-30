"""Projection lens with a long working distance, 9 elements, 27.19 mm, 50 times. Optiland 0.7.1.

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
DISTANCE = 1322.0  # of the object

ROWS = [  # radius, thickness, index
    (52.7, 4.0, 1.7847),  # 1
    (-354.95, 0.2, None),
    (217.809, 2.5, 1.717),
    (22.36, 14.7, None),
    (42.07, 3.0, 1.6779),  # 5
    (21.047, 65.1, None),
    (-130.413, 6.3, 1.62041),
    (-42.4, 10.0, None),
    (-173.84, 4.0, 1.744),
    (50.25, 10.0, 1.50032),  # 10
    (-67.38, 3.0, None),
    (311.42, 7.5, 1.50032),
    (-40.393, 2.4, 1.744),
    (-242.51, 0.8, None),
    (74.129, 5.2, 1.62041),  # 15
    (-123.061, 82.96, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4426136A/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:4]))
out["f2"] = focal_length(build(ROWS[4:6]))
lens = build(ROWS, distance=DISTANCE)
out["image_distance"] = focus(lens)
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
