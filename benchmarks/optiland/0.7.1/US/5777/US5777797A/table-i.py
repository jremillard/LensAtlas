"""Endoscope objective for a bundle of glass fibers, field 120 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5363, 1.8155),  # 1
    (1.1155, 1.3274, None),
    (13.8639, 1.9174, 1.80518),
    (INF, 0.0536, None),
    (INF, 1.5151, 1.713),  # 5
    (-2.459, 1.2738, None),
    (2.9887, 1.676, 1.62041),
    (-1.9857, 0.5363, 1.80517),
    (-4.7894, 1.4648, None),
    (INF, 0.4, 1.51633),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5777797A/table-i")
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
out["f_rear"] = focal_length(build(ROWS[4:9]))
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
