"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (277.551, 27.225, 1.50378),  # 1
    (1639.988, 0.408, None),
    (134.694, 9.225, 1.56873),
    (63.474, 31.592, None),
    (187.755, 7.388, 1.51823),  # 5
    (65.483, 22.449, None),
    (INF, 4.898, 1.51633),
    (INF, 6.531, None),
    (246.939, 57.143, 1.80518),
    (-453.148, 16.327, None),  # 10
    (1755.101, 40.816, 1.7859),
    (-131.478, 0.408, None),
    (-246.939, 7.878, 1.80518),
    (176.858, 14.041, None),
    (-649.13, 6.122, 1.80518),  # 15
    (163.265, 34.694, 1.7725),
    (-147.092, 0.408, None),
    (298.396, 20.408, 1.83481),
    (-486.238, 150.855, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4025168A/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_a"] = focal_length(build(ROWS[0:8]))
out["f_b"] = focal_length(build(ROWS[0:14]))
print(json.dumps(out))
