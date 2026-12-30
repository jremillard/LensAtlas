"""Zoom lens, 7 elements, 1 to 1.5698 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14
    1: (0.733, 1.344),
    2: (0.034, 1.759126),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (1.5607, 0.134, 1.8044),  # 1
        (0.5778, 0.293, None),
        (-1.5359, 0.138, 1.79952),
        (2.6583, 0.006, None),
        (1.3427, 0.172, 1.72342),  # 5
        (-1.9997, d6, None),
        (1.6325, 0.14, 1.61484),
        (-3.1941, 0.014, None),
        (0.7374, 0.172, 1.62374),
        (2.8402, 0.167, None),  # 10
        (-1.3876, 0.123, 1.7847),
        (0.7343, 0.052, None),
        (2.7624, 0.069, 1.6393),
        (-0.725, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4323302A/embodiment-7")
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
out["f_II"] = focal_length(build(table[6:14]))
print(json.dumps(out))
