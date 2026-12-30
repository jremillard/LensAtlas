"""Relay lens at natural size, NA 0.32, for deep red light. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 0.99  # of the object

ROWS = [  # radius, thickness, index
    (INF, 12.7, 1.512802),  # 1
    (INF, 2.0, None),
    (-684.98492, 5.0, 1.790843),
    (90.83981, 19.9, None),
    (-155.98445, 12.0, 1.739564),  # 5
    (-81.13535, 26.4, None),
    (-291.02215, 22.0, 1.765243),
    (-78.87721, 0.5, None),
    (80.15732, 20.0, 1.765243),
    (-1340.7257, 3.0, None),  # 10
    (57.57686, 18.0, 1.584386),
    (-137.15029, 4.0, 1.790843),
    (36.71642, 13.5, None),
    (INF, 13.5, None),
    (-36.71642, 4.0, 1.790843),  # 15
    (137.15029, 18.0, 1.584386),
    (-57.57686, 3.0, None),
    (1340.7257, 20.0, 1.765243),
    (-80.15732, 0.5, None),
    (78.87721, 22.0, 1.765243),  # 20
    (291.02215, 26.4, None),
    (81.13535, 12.0, 1.739564),
    (155.98445, 19.9, None),
    (-90.83981, 5.0, 1.790843),
    (684.98492, 2.0, None),  # 25
    (INF, 12.7, 1.512802),
    (INF, 0.99, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5886835A/table-2")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
