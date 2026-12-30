"""Zoom lens, 7 elements, 1 to 1.5956 mm, f/3.2. Optiland 0.7.1.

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
    1: (0.761, 1.339),
    2: (0.034, 1.766131),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (2.0924, 0.152, 1.744),  # 1
        (0.6377, 0.25, None),
        (-2.4324, 0.172, 1.734),
        (1.6607, 0.04, None),
        (1.2417, 0.155, 1.72342),  # 5
        (-3.4749, d6, None),
        (1.6372, 0.196, 1.6233),
        (-1.9165, 0.0139, None),
        (0.7335, 0.101, 1.62299),
        (3.2318, 0.101, None),  # 10
        (-1.6623, 0.287, 1.7847),
        (0.7394, 0.052, None),
        (-17.2781, 0.069, 1.6134),
        (-0.6832, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4323302A/embodiment-2")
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
