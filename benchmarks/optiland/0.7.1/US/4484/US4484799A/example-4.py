"""Wide-angle zoom lens, 8 elements, 1 to 1.53634 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (0.9329701, 1.286045),
    2: (0.174217, 1.620254),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (1.419097, 0.053812, 1.80518),  # 1
        (0.667306, 0.306057, None),
        (-21.296539, 0.047088, 1.744),
        (1.000975, 0.016816, None),
        (0.892106, 0.1648, 1.80518),  # 5
        (11.4008, d6, None),
        (3.956883, 0.089799, 1.72),
        (-2.745535, 0.006727, None),
        (0.73595, 0.101907, 1.72),
        (5.354656, 0.132849, None),  # 10
        (-1.590186, 0.235429, 1.80518),
        (0.822319, 0.037669, None),
        (-2.850234, 0.075, 1.77252),
        (-0.723278, 0.006727, None),
        (-18.87196, 0.047086, 1.72342),  # 15
        (-4.339623, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4484799A/example-4")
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
out["fg1"] = focal_length(build(table[0:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
