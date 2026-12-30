"""Relay lens that steadies the picture, 1.27 times, f/2, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 11.183  # of the object

ROWS = [  # radius, thickness, index
    (-262.604, 5.0, 1.83481),  # 1
    (-18.282, 1.376, None),
    (20.743, 7.66, 1.6968),
    (-14.308, 3.987, 1.6398),
    (13.256, 5.449, None),  # 5
    (-8.174, 2.784, 1.68893),
    (335.476, 7.468, 1.618),
    (-15.05, 2.818, None),
    (-189.757, 3.779, 1.804),
    (-29.93, 0.5, None),  # 10
    (INF, 10.0, None),
    (100.0, 2.6, 1.48749),
    (-100.0, 6.843, None),
    (14.208, 7.0, 1.618),
    (18.989, 3.0, 1.53172),  # 15
    (9.251, 5.872, None),
    (-12.15, 6.0, 1.69895),
    (26.622, 5.888, 1.618),
    (-18.921, 1.678, None),
    (35.122, 4.339, 1.83481),  # 20
    (-80.998, 0.0, None),
    (INF, 3.5, 1.51633),
    (INF, 25.08165, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069736A/embodiment-3")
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
out["image"] = focus(lens)
print(json.dumps(out))
