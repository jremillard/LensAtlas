"""Relay lens for a head-mounted display, 1.18 and 0.82 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 25.72  # of the object

POSITIONS = {  # d2, d8
    1: (23.346, 26.329),
    2: (49.575, 0.1),
}


def rows(d2, d8):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-343.355, 6.0, 1.6968),  # 1
        (-43.237, d2, None),
        (28.365, 10.0, 1.6968),
        (-115.021, 8.429, None),
        (-29.549, 5.0, 1.5487),  # 5
        (13.535, 13.18, None),
        (200.0, 18.145, 1.6968),
        (-27.43, d8, None),
        (176.339, 3.0, 1.6398),
        (24.047, 22.0, 1.5163),  # 10
        (-50.384, 51.008, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587836A/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
