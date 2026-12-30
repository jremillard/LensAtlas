"""Telephoto lens, 13 elements, 195 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16, d23
    1: (INF, 19.0, 15.541, 64.705072),
    2: (1680.1, 26.8726, 7.6684, 64.758572),
}


def rows(d10, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (127.7528, 13.0, 1.49782),  # 1
        (611.7092, 0.3, None),
        (95.4761, 21.0, 1.49782),
        (-551.5251, 4.0, 1.7335),
        (172.3337, 1.0, None),  # 5
        (85.7595, 10.0, 1.49782),
        (227.7262, 1.0, None),
        (84.075, 3.0, 1.77279),
        (40.7485, 22.0, 1.49782),
        (718.7147, d10, None),  # 10
        (-280.356, 4.0, 1.80384),
        (-88.3062, 3.0, 1.67025),
        (65.1793, 4.0, None),
        (-240.8586, 7.0, 1.84042),
        (-40.661, 3.0, 1.64),  # 15
        (48.0239, d16, None),
        (INF, 1.2, None),
        (87.9799, 5.0, 1.7481),
        (-135.744, 2.6, None),
        (-45.0, 3.0, 1.79504),  # 20
        (-107.1007, 3.0, None),
        (-362.7077, 4.5, 1.67025),
        (-52.8708, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7411745B2/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
