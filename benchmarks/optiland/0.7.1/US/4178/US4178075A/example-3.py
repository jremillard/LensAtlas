"""Objective for an image intensifier tube, with barrel distortion, 9 elements, 100 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (84.656, 8.738, 1.788309),  # 1
    (237.497, 3.28, None),
    (INF, 67.327, 1.805182),
    (INF, 4.318, None),
    (INF, 2.927, 1.5168),  # 5
    (INF, 4.463, None),
    (-106.926, 3.615, 1.805182),
    (138.238, 8.599, None),
    (INF, 7.201, 1.689002),
    (-103.696, 0.366, None),  # 10
    (67.01, 10.787, 1.620411),
    (304.786, 19.398, None),
    (64.84, 28.629, 1.620411),
    (-64.84, 3.659, 1.647689),
    (199.056, 17.247, None),  # 15
    (-99.945, 2.883, 1.698951),
    (195.763, 4.806, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4178075A/example-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
