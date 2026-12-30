"""Zoom lens, 11 elements, 69.3 to 294 mm, f/4.69 to 6.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d12, d20
    1: (3.6, 31.403, 10.077, 38.529662),
    2: (29.972, 25.592, 12.375, 39.033988),
    3: (55.757, 2.0, 16.114, 64.511764),
}


def rows(d5, d10, d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (88.0, 5.386, 1.5168),  # 1
        (-470.597, 0.2, None),
        (116.0, 1.5, 1.62004),
        (38.4, 7.368, 1.5168),
        (262.431, d5, None),  # 5
        (-115.0, 1.0, 1.6968),
        (18.736, 4.257, 1.80518),
        (75.513, 2.005, None),
        (-53.736, 1.0, 1.801),
        (122.0, d10, None),  # 10
        (92.248, 3.551, 1.5168),
        (-55.188, d12, None),
        (37.517, 5.015, 1.497),
        (-37.517, 1.0, 1.72825),
        (-271.936, 4.5, None),  # 15
        (INF, 40.717, None),
        (110.794, 3.336, 1.68893),
        (-32.526, 1.096, None),
        (-25.909, 1.0, 1.7725),
        (130.0, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10698189B2/example-4")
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
