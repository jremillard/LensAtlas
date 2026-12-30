"""Zoom lens, 8 elements, 1 to 1.4129 mm. Optiland 0.7.1.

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
    1: (0.652306, 0.983864),
    2: (0.026303, 1.1619),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-3.469859, 0.042084, 1.6668),  # 1
        (1.968508, 0.111389, None),
        (-3.052796, 0.036824, 1.51633),
        (2.379244, 0.060974, None),
        (6.985912, 0.08946, 1.80518),  # 5
        (-2.586222, d6, None),
        (0.855443, 0.072317, 1.62041),
        (2.323628, 0.005261, None),
        (0.541836, 0.095136, 1.62041),
        (1.961966, 0.005261, None),  # 10
        (0.465534, 0.069411, 1.6968),
        (0.823975, 0.028607, None),
        (3.067231, 0.065981, 1.80518),
        (0.349174, 0.051509, None),
        (47.595852, 0.040222, 1.80518),  # 15
        (-1.361446, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4294521A/example-2")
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
