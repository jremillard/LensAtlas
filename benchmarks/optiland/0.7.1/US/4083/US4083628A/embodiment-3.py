"""Symmetrical copying lens, 6 elements, f/8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (0.1591, 0.027, 1.63854),  # 1
    (0.3057, 0.018, 1.58144),
    (0.1309, 0.0328, None),
    (0.2247, 0.0282, 1.53996),
    (0.3209, 0.02125, None),  # 5
    (INF, 0.02125, None),
    (-0.3209, 0.0282, 1.53996),
    (-0.2247, 0.0328, None),
    (-0.1309, 0.018, 1.58144),
    (-0.3057, 0.027, 1.63854),  # 10
    (-0.1591, 1.876475, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4083628A/embodiment-3")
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
out["f_g1"] = focal_length(build(ROWS[0:3]))
out["f_e3"] = focal_length(build(ROWS[3:5]))
print(json.dumps(out))
