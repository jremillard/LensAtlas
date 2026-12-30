"""Zoom lens, 8 elements, 1 to 1.41073 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (0.650564, 0.972184),
    2: (0.026232, 1.148903),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-5.36654, 0.041972, 1.6481),  # 1
        (1.576775, 0.106333, None),
        (-6.201956, 0.036725, 1.51633),
        (2.10043, 0.084162, None),
        (3.036415, 0.081811, 1.80518),  # 5
        (-7.125202, d6, None),
        (0.645669, 0.097621, 1.62041),
        (2.247986, 0.005246, None),
        (0.558079, 0.089936, 1.62041),
        (1.842916, 0.005246, None),  # 10
        (0.46429, 0.059361, 1.6968),
        (0.689567, 0.043619, None),
        (22.459594, 0.037903, 1.80518),
        (0.364344, 0.052031, None),
        (-7.104266, 0.041437, 1.80518),  # 15
        (-0.967889, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4294521A/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_front"] = focal_length(build(table[0:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
