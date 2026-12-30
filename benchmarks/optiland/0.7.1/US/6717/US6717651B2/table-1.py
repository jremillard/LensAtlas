"""Relay lens for the field stop of a wafer stepper, 13 elements, magnification -4, 248 nm. Optiland 0.7.1.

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
DISTANCE = 30.72  # of the object

ROWS = [  # radius, thickness, index
    (-68.55, 13.81, 1.50834),  # 1
    (-40.75, 18.11, None),
    (-39.48, 55.0, 1.50834),
    (-75.55, 1.0, None),
    (-1988.7, 43.85, 1.50834),  # 5
    (-150.26, 2.0, None),
    (160.42, 38.48, 1.50834),
    (2663.74, 43.07, None),
    (228.98, 45.0, 1.50834),
    (115.51, 28.67, None),  # 10
    (INF, 1.5, 1.50834),
    (INF, 69.45, None),
    (-78.85, 37.23, 1.50834),
    (-111.96, 1.06, None),
    (508.91, 55.65, 1.50834),  # 15
    (-890.32, 36.53, None),
    (196.4, 35.0, 1.50834),
    (2086.2, 2.57, None),
    (149.03, 12.67, 1.50834),
    (117.09, 327.91, None),  # 20
    (85.54, 27.87, 1.50834),
    (308.07, 16.73, None),
    (-245.82, 8.6, 1.50834),
    (79.72, 45.0, None),
    (-56.7, 20.0, 1.50834),  # 25
    (-63.89, 1.31, None),
    (331.68, 18.0, 1.50834),
    (-313.87, 114.39, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6717651B2/table-1")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
