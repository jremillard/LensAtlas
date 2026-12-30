"""Zoom lens, 11 elements, 29.019 to 86.513 mm, f/3.7 to 10.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (2.89, 9.07, 8.48279),
    2: (8.63, 1.57, 56.380263),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-29.22, 1.15, 1.84666),  # 1
        (-63.28, 0.1, None),
        (173.961, 3.4, 1.58913),
        (-26.734, d4, None),
        (-15.939, 0.85, 1.8042),  # 5
        (9.301, 3.08, 1.72825),
        (-56.868, 0.37, None),
        (21.385, 3.86, 1.51823),
        (-7.731, 6.1, 1.7859),
        (-12.206, 0.1, None),  # 10
        (32.85, 2.8, 1.5168),
        (-11.482, 0.8, 1.84666),
        (-34.5, 1.2, None),
        (INF, d14, None),
        (-82.495, 2.9, 1.80518),  # 15
        (-16.65, 0.1, None),
        (-22.913, 1.0, 1.62299),
        (62.21, 3.89, None),
        (-10.996, 1.2, 1.757),
        (-89.15, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724192A/embodiment-2")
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
