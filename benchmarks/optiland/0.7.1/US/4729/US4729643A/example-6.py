"""Zoom lens, 12 elements, 72.05 to 203.7 mm, f/4.12 to 5.78. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d20
    1: (4.06, 23.56, 39.765),
    2: (23.06, 14.06, 44.415),
    3: (31.73, 2.39, 61.576),
}


def rows(d3, d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.231, 1.4, 1.80518),  # 1
        (35.694, 6.6, 1.5168),
        (-252.543, d3, None),
        (-73.421, 1.0, 1.6968),
        (21.738, 3.5, 1.80518),  # 5
        (54.818, 2.6, None),
        (-51.034, 1.0, 1.60311),
        (408.728, d8, None),
        (231.716, 4.1, 1.48749),
        (-36.919, 0.3, None),  # 10
        (33.094, 3.2, 1.48749),
        (97.288, 0.3, None),
        (42.705, 4.3, 1.48749),
        (-46.511, 1.0, 1.80518),
        (296.242, 25.0, None),  # 15
        (-342.143, 1.0, 1.744),
        (25.003, 4.0, 1.5927),
        (-27.813, 5.8, None),
        (-20.345, 1.0, 1.6968),
        (-103.317, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4729643A/example-6")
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
