"""Wide-angle lens with attachment, 10 elements, 27.105 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (78.609, 3.0, 1.8061),  # 1
    (23.594, 7.43, None),
    (74.332, 4.6, 1.8052),
    (-175.707, 2.0, 1.72),
    (37.399, 1.74, None),  # 5
    (24.504, 9.34, 1.5168),
    (-100.06, 1.0, None),
    (171.0, 2.5, 1.607),
    (13.603, 7.22, None),
    (26.71, 4.0, 1.72),  # 10
    (-246.68, 5.32, None),
    (44.448, 5.5, 1.617),
    (-26.718, 4.78, None),
    (-17.288, 1.5, 1.785),
    (51.1, 1.31, None),  # 15
    (-35.1, 2.46, 1.72),
    (-16.708, 0.2, None),
    (-81.42, 2.2, 1.762),
    (-27.96, 39.78484, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4367928A/table-i-with-table-vi")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
out["fg2"] = focal_length(build(ROWS[2:5]))
out["fg3"] = focal_length(build(ROWS[5:7]))
print(json.dumps(out))
