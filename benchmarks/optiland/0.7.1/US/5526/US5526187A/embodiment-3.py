"""Zoom lens, 11 elements, 28.987 to 74.866 mm, f/3.85 to 9.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (6.903, 8.004759),
    2: (2.5, 45.8113),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-27.464, 1.79, 1.7495),  # 1
        (-32.311, 0.1, None),
        (-127.426, 3.5, 1.63854),
        (-25.565, 1.0, None),
        (-17.891, 5.0, 1.835),  # 5
        (9.029, 4.95, 1.69895),
        (-45.408, 0.1, None),
        (15.668, 2.5, 1.51823),
        (-10.452, 4.55, 1.834),
        (-14.471, 0.1, None),  # 10
        (76.301, 2.31, 1.5168),
        (-10.257, 5.0, 1.84666),
        (-23.028, d13, None),
        (-114.03, 2.14, 1.72825),
        (-14.228, 1.01, None),  # 15
        (-13.926, 1.1, 1.7725),
        (73.995, 3.26, None),
        (-8.981, 3.0, 1.757),
        (-32.427, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5526187A/embodiment-3")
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
print(json.dumps(out))
