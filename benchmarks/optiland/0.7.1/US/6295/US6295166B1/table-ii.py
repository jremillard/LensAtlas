"""Projection lens, 5 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.3007, 0.0932, 1.6204),  # 1
    (0.6069, 0.1576, None),
    (0.4082, 0.0789, 1.6204),
    (5.2038, 0.0639, None),
    (-0.2777, 0.0201, 1.8052),  # 5
    (0.4321, 0.1421, None),
    (-0.7541, 0.1059, 1.67),
    (-0.4968, 0.0023, None),
    (0.8614, 0.0746, 1.7015),
    (-0.8225, 0.054, None),  # 10
    (INF, 0.3556, 1.5163),
    (INF, 0.1474365, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6295166B1/table-ii")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["F12"] = focal_length(build(ROWS[0:4]))
radius, thickness, index = ROWS[4]
out["F3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)]))
radius, thickness, index = ROWS[8]
out["F5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)]))
print(json.dumps(out))
