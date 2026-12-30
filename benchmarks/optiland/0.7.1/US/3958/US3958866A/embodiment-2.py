"""Symmetric copying lens with seven lenses, F/4.5. Optiland 0.7.1.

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
    (30.062, 7.17, 1.816),  # 1
    (61.62, 4.1, 1.6727),
    (21.731, 2.22, None),
    (32.979, 2.91, 1.7432),
    (48.451, 3.0, None),  # 5
    (659.947, 3.12, 1.5311),
    (-659.947, 3.0, None),
    (-48.451, 2.91, 1.7432),
    (-32.979, 2.22, None),
    (-21.731, 4.1, 1.6727),  # 10
    (-61.62, 7.17, 1.816),
    (-30.062, 80.14834, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3958866A/embodiment-2")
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
out["f2"] = focal_length(build(ROWS[1:3]))
out["f4"] = focal_length(build(ROWS[5:7]))
print(json.dumps(out))
