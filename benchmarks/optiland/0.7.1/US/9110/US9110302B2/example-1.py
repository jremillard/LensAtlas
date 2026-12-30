"""Endoscope objective, 9 elements, 1.14 to 1.4 mm, f/6.15 to 7.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.057  # no value depends on it

POSITIONS = {  # d11, d16
    1: (0.28, 1.64),
    2: (1.68, 0.24),
}


def rows(d11, d16):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 0.35, 1.883),  # 1
        (1.132, 0.8, None),
        (INF, 0.4, 1.521),
        (INF, 0.25, None),
        (-3.398, 1.7, 1.58144),  # 5
        (-2.28, 0.3, None),
        (6.543, 0.8, 1.51742),
        (-1.322, 0.3, 1.92286),
        (-2.049, 0.05, None),
        (INF, 0.03, None),  # 10
        (INF, d11, None),
        (INF, 0.03, None),
        (INF, 0.3, 1.7725),
        (1.354, 0.55, 1.72825),
        (3.521, 0.18, None),  # 15
        (INF, d16, None),
        (4.48, 1.15, 1.816),
        (-5.772, 0.05, None),
        (4.703, 1.53, 1.618),
        (-2.32, 0.35, 1.92286),  # 20
        (10.721, 0.15, None),
        (INF, 0.4, 1.523),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 0.01, 1.513),  # 25
        (INF, 0.65, 1.5051),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110302B2/example-1")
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
