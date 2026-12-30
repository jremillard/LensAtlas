"""Zoom lens, 14 elements, 102 to 294.784 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d24
    1: (1.211, 37.463, 23.112, 67.041979),
    2: (53.511, 1.061, 7.214, 67.043524),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (249.101, 2.0, 1.71736),  # 1
        (90.1, 7.5, 1.48749),
        (-279.981, 0.2, None),
        (83.989, 6.5, 1.48749),
        (3244.26, d5, None),  # 5
        (-543.38, 3.0, 1.80518),
        (-59.953, 1.0, 1.717),
        (56.327, 4.5, None),
        (-58.963, 1.0, 1.713),
        (66.292, 2.7, 1.80518),  # 10
        (643.454, d11, None),
        (108.117, 6.0, 1.51835),
        (-36.4, 1.0, 1.71736),
        (-68.495, d14, None),
        (59.608, 4.5, 1.50137),  # 15
        (-89.577, 7.5, None),
        (-65.081, 1.5, 1.71736),
        (-3218.0, 0.2, None),
        (26.949, 4.9, 1.5168),
        (31.637, 49.0, None),  # 20
        (-20.2, 1.5, 1.713),
        (-46.508, 0.2, None),
        (184.131, 3.5, 1.57501),
        (-49.324, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4641928A/embodiment-2")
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
