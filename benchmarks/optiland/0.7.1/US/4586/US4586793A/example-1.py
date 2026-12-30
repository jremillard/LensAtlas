"""Zoom lens, 10 elements, 100 to 194.6 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (68.18, 115.07),
    2: (24.27, 152.9),
    3: (2.18, 189.94),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (178.634, 6.27, 1.6968),  # 1
        (56.371, 23.92, None),
        (-382.453, 4.87, 1.6968),
        (249.001, 6.12, None),
        (104.352, 8.4, 1.7552),  # 5
        (311.818, d6, None),
        (355.217, 8.39, 1.60311),
        (-220.166, 0.27, None),
        (91.776, 9.32, 1.60311),
        (277.367, 6.72, None),  # 10
        (INF, 0.0, None),
        (73.036, 10.49, 1.58913),
        (329.914, 2.28, None),
        (-490.027, 17.11, 1.84666),
        (61.576, 3.83, None),  # 15
        (166.722, 12.06, 1.7495),
        (-109.306, 2.47, None),
        (-1621.772, 8.56, 1.58144),
        (81.85, 5.95, None),
        (145.805, 9.11, 1.6727),  # 20
        (2517.126, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4586793A/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
