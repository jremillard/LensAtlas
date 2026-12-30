"""Endoscope objective, 10 elements, 1 to 1.071 mm, f/9.15 to 12.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d10, d13
    1: (14.613, 0.343, 0.831),
    2: (1.927, 1.003, 0.17),
}


def rows(d10, d13):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.379, 1.88299),  # 1
        (1.314, 0.644, None),
        (INF, 0.325, 2.001),
        (INF, 0.206, None),
        (-25.34, 0.65, 1.80264),  # 5
        (-1.509, 0.336, 1.43875),
        (1.041, 1.461, None),
        (2.486, 0.698, 1.497),
        (-1.764, 0.539, None),
        (INF, d10, None),  # 10
        (-1.753, 0.357, 1.89286),
        (-0.613, 0.271, 2.00069),
        (-2.119, d13, None),
        (-3.502, 0.433, 1.497),
        (-1.502, 0.108, None),  # 15
        (-17.919, 0.606, 1.43875),
        (-1.164, 0.325, 1.94595),
        (-1.895, 1.126, None),
        (INF, 1.732, 1.88299),
        (INF, 1.732, 1.88299),  # 20
        (INF, 0.433, 1.47144),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12153204B2/example-5")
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
