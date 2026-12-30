"""Telephoto lens, 15 elements, 585.79 mm, f/4.12. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (286.629, 16.2, 1.48749),  # 1
    (-880.98, 65.94, None),
    (161.292, 15.8, 1.43387),
    (-824.201, 1.11, None),
    (-528.597, 4.0, 1.7495),  # 5
    (235.619, 59.99, None),
    (100.762, 13.8, 1.43387),
    (2169.151, 0.91, None),
    (72.216, 6.0, 1.51633),
    (58.679, 64.97, None),  # 10
    (684.025, 3.0, 1.92286),
    (-443.346, 2.7, 1.7495),
    (127.036, 41.45, None),
    (INF, 4.4, None),
    (130.503, 3.76, 1.8061),  # 15
    (75.938, 6.53, 1.60311),
    (-599.947, 2.52, None),
    (70.907, 4.88, 1.84666),
    (-121.453, 2.68, 1.72916),
    (44.211, 3.54, None),  # 20
    (-102.891, 1.5, 1.804),
    (105.801, 1.98, None),
    (71.196, 2.88, 1.78472),
    (413.138, 28.03, None),
    (247.878, 5.79, 1.7495),  # 25
    (-39.66, 1.8, 1.92286),
    (-257.888, 26.16, None),
    (INF, 2.63, 1.51633),
    (INF, 76.420392, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7948691B2/embodiment-6")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
