"""Telecentric video lens 18.3 mm f/1.6, short end of a zoom. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.92  # no value depends on it

ROWS = [  # radius, thickness, index
    (112.519, 2.5, 1.805),  # 1
    (63.5, 8.9, 1.622),
    (354.673, 0.1, None),
    (78.011, 6.83, 1.622),
    (413.791, 2.051, None),  # 5
    (74.511, 1.5, 1.696),
    (36.371, 6.89, None),
    (-78.902, 1.5, 1.696),
    (20.974, 4.24, 1.805),
    (39.997, 58.265, None),  # 10
    (55.725, 3.6, 1.622),
    (-114.147, 0.1, None),
    (28.944, 1.34, 1.805),
    (17.26, 6.0, 1.622),
    (1983.433, 11.114, None),  # 15
    (-98.122, 4.3, 1.805),
    (-11.858, 1.5, 1.696),
    (33.541, 2.57, None),
    (-10.993, 4.43, 1.805),
    (25.845, 6.14, 1.658),  # 20
    (-16.308, 0.18, None),
    (-184.976, 5.1, 1.568),
    (-28.828, 0.13, None),
    (32.121, 4.5, 1.568),
    (-127.822, 24.39377, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4588265A/standard-objective")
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
