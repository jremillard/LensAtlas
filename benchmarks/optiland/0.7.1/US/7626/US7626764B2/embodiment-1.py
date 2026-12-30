"""Projection lens, four elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 902.0  # of the object

ROWS = [  # radius, thickness, index
    (28.05737, 12.0, 1.696797),  # 1
    (35.18796, 22.53765, None),
    (INF, 7.933927, None),
    (-14.61593, 9.688149, 1.84666),
    (-22.67261, 1.0, None),  # 5
    (INF, 12.0, 1.696797),
    (-47.49873, 53.24028, None),
    (67.60116, 12.0, 1.5168),
    (INF, 4.6, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626764B2/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
radius, thickness, index = ROWS[7]
out["f4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
print(json.dumps(out))
