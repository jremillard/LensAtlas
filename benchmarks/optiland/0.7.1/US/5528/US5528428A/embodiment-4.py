"""Camera lens, 7 elements, 28.9 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (18.08, 1.5, 1.56384),  # 1
    (9.401, 3.26, None),
    (13.713, 4.18, 1.80218),
    (-28.737, 1.1, 1.61293),
    (17.068, 5.0, None),  # 5
    (48.775, 3.14, 1.80218),
    (-11.832, 1.0, 1.68893),
    (38.22, 1.22, None),
    (-40.592, 3.3, 1.79668),
    (-12.91, 1.6, None),  # 10
    (-9.672, 2.0, 1.58144),
    (-14.78, 21.75914, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5528428A/embodiment-4")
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
out["f1"] = focal_length(build(ROWS[0:2]))
out["f5"] = focal_length(build(ROWS[10:12]))
print(json.dumps(out))
