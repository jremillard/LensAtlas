"""Zoom lens, 8 elements, 235.3 mm, f/11. Optiland 0.7.1.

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
DISTANCE = 379.18  # of the object

ROWS = [  # radius, thickness, index
    (187.328, 8.4, 1.651),  # 1
    (78.6647, 31.8409, None),
    (68.7752, 11.28, 1.651),
    (-147.852, 7.2, 1.526),
    (385.7787, 0.5, None),  # 5
    (35.0314, 6.48, 1.633),
    (30.6058, 25.941, None),
    (-70.4804, 6.48, 1.746),
    (1518.4936, 4.4984, None),
    (-4192.0727, 7.2, 1.591),  # 10
    (-25.5272, 11.68, 1.645),
    (-67.6515, 0.5, None),
    (-2415.7485, 8.4, 1.651),
    (-294.0486, 450.261, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4331388A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
