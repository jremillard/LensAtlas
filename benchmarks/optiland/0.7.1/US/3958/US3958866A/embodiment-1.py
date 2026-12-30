"""Symmetric copying lens with seven lenses, F/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.077, 5.16, 1.7859),  # 1
    (146.415, 3.55, None),
    (165.149, 2.3, 1.6727),
    (21.543, 2.42, None),
    (32.091, 2.86, 1.72),  # 5
    (47.368, 2.91, None),
    (407.04, 3.06, 1.5317),
    (-407.04, 2.91, None),
    (-47.368, 2.86, 1.72),
    (-32.091, 2.42, None),  # 10
    (-21.543, 2.3, 1.6727),
    (-165.149, 3.55, None),
    (-146.415, 5.16, 1.7859),
    (-30.077, 77.68568, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3958866A/embodiment-1")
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
out["f2"] = focal_length(build(ROWS[2:4]))
out["f4"] = focal_length(build(ROWS[6:8]))
print(json.dumps(out))
