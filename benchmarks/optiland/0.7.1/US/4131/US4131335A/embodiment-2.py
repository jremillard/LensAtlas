"""Camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.051  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.625, 0.066, 1.8044),  # 1
    (3.58, 0.002, None),
    (0.343, 0.053, 1.8044),
    (0.512, 0.0022, None),
    (0.814, 0.031, 1.84666),  # 5
    (0.277, 0.19, None),
    (-0.335, 0.049, 1.68893),
    (-1.518, 0.077, 1.8061),
    (-0.495, 0.002, None),
    (-5.346, 0.042, 1.734),  # 10
    (-0.629, 0.8167394, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4131335A/embodiment-2")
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
out["f12"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
