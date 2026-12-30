"""Zoom lens, 9 elements, 1 to 2.16 mm, f/1.4 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d6, d19
    1: (4.208, 1.865, 1.513019),
    2: (0.771, 0.539, 2.839225),
}


def rows(d5, d6, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (12.365, 0.278, 1.834),  # 1
        (2.111, 1.261, None),
        (-5.707, 0.25, 1.48749),
        (3.282, 0.667, 1.84666),
        (17.29, d5, None),  # 5
        (INF, d6, None),
        (26.849, 0.536, 1.713),
        (-4.952, 0.028, None),
        (3.764, 0.556, 1.8061),
        (47.226, 0.303, None),  # 10
        (-3.556, 0.25, 1.80518),
        (7.442, 0.631, None),
        (43.892, 0.656, 1.801),
        (-3.458, 0.028, None),
        (3.458, 0.25, 1.84666),  # 15
        (1.784, 1.111, 1.48749),
        (-20.779, 0.0, None),
        (INF, 0.972, 1.49782),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6683730B2/embodiment-4")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
