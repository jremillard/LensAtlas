"""Copying lens that zooms with gas pressure, 6 elements, set to 0.633x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 389.544  # of the object

ROWS = [  # radius, thickness, index
    (52.326, 10.763, 1.62041),  # 1
    (110.73, 8.37, 1.0),
    (49.551, 7.271, 1.62041),
    (108.785, 4.385, 1.59551),
    (33.266, 19.338, 1.0075),  # 5
    (INF, 19.338, 1.0075),
    (-33.266, 4.385, 1.59551),
    (-108.785, 7.271, 1.62041),
    (-49.551, 8.37, 1.0),
    (-110.73, 10.763, 1.62041),  # 10
    (-52.326, 221.422, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4758072A/magnification-0-633x")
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
