"""Endoscope objective, 9 elements, 1.11 to 1.4 mm, f/5.92 to 7.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.055  # no value depends on it

POSITIONS = {  # d11, d14
    1: (0.01, 1.68),
    2: (1.61, 0.08),
}


def rows(d11, d14):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.35, 1.883),  # 1
        (1.144, 0.58, None),
        (INF, 0.4, 1.521),
        (INF, 0.15, None),
        (-3.09, 1.9, 1.58144),  # 5
        (-2.598, 0.1, None),
        (12.217, 0.7, 1.58144),
        (-1.073, 0.3, 1.92286),
        (-1.786, 0.1, None),
        (INF, 0.2, None),  # 10
        (INF, d11, None),
        (INF, 0.3, 1.7725),
        (1.398, 0.65, 1.72825),
        (3.845, d14, None),
        (INF, 0.35, None),  # 15
        (7.303, 1.0, 1.83481),
        (-4.3, 0.05, None),
        (4.95, 1.45, 1.6968),
        (-2.4, 0.3, 1.92286),
        (8.739, 0.33, None),  # 20
        (INF, 0.4, 1.523),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 0.01, 1.513),
        (INF, 0.65, 1.5051),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110302B2/example-3")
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
