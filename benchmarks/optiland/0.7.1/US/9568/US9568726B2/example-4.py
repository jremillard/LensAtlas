"""Endoscope objective, 6 elements, 1.005 to 0.995 mm, f/5.9 to 5.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.3185, 0.677),
    2: (0.5666, 0.4289),
}


def rows(d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.32, 1.883),  # 1
        (0.8134, 0.6081, None),
        (-3.3652, 0.4, 1.883),
        (-7.062, d4, None),
        (1.3621, 0.48, 1.64769),  # 5
        (1.6153, d6, None),
        (INF, 0.085, None),
        (2.7557, 1.036, 1.58144),
        (-2.7539, 0.7967, None),
        (2.9158, 1.07, 1.58913),  # 10
        (-1.4447, 0.425, 1.92286),
        (-3.866, 1.5479, None),
        (INF, 0.6, 1.521),
        (INF, 0.5, 1.51633),
        (INF, 0.01, 1.513),  # 15
        (INF, 0.5, 1.61062),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568726B2/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
