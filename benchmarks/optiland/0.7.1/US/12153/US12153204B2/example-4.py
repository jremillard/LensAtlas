"""Endoscope objective, 10 elements, 1 to 0.935 mm, f/9.17 to 12.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.047  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (13.661, 0.748, 0.643),
    2: (1.801, 0.678, 0.714),
}


def rows(d7, d9):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.354, 1.88299),  # 1
        (1.101, 0.579, None),
        (INF, 0.304, 2.001),
        (INF, 0.364, None),
        (-4.092, 0.486, 1.79887),  # 5
        (-1.372, 0.822, 1.43875),
        (-1.58, d7, None),
        (-1.857, 0.415, 1.755),
        (1.967, d9, None),
        (INF, 0.068, None),  # 10
        (1.006, 0.618, 1.57968),
        (-0.674, 0.253, 1.90094),
        (-3.002, 0.81, None),
        (3.268, 0.921, 1.43875),
        (-7.612, 0.101, None),  # 15
        (2.003, 0.78, 1.43875),
        (-1.037, 0.354, 1.95227),
        (-2.703, 1.255, None),
        (INF, 1.619, 1.88299),
        (INF, 1.619, 1.88299),  # 20
        (INF, 0.405, 1.47144),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12153204B2/example-4")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
