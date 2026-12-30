"""Converter lens, 4 elements, -42.372 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = -25.412  # of the object

ROWS = [  # radius, thickness, index
    (41.83, 2.3, 1.49108),  # 1
    (-13.524, 0.25, None),
    (-19.219, 0.9, 1.78797),
    (14.754, 2.2, 1.64831),
    (-44.315, 0.5, None),  # 5
    (-12.596, 0.9, 1.78797),
    (-32.462, 38.26, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4768868A/example-14")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
out["f_group_1"] = focal_length(build(ROWS[0:2]))
out["f_group_2"] = focal_length(build(ROWS[2:5]))
out["f_group_3"] = focal_length(build(ROWS[5:7]))
print(json.dumps(out))
