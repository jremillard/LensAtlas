"""Telephoto lens, 8 elements, 1 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.43421, 0.07249, 1.79226),  # 1
    (1.35176, 0.00362, None),
    (0.73181, 0.10903, 1.80689),
    (0.24698, 0.02175, None),
    (0.29572, 0.05075, 1.75844),  # 5
    (1.25058, 0.029, None),
    (-2.12955, 0.0145, 1.56181),
    (0.18124, 0.029, 1.76255),
    (0.27597, 0.23372, None),
    (0.93143, 0.06524, 1.51357),  # 10
    (-0.38702, 0.029, None),
    (-0.26259, 0.03562, 1.76859),
    (-1.12665, 0.06835, 1.80984),
    (-0.33502, 0.6127149, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-8")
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
out["f1"] = focal_length(build(ROWS[0:6]))
out["f2"] = focal_length(build(ROWS[6:9]))
out["f3"] = focal_length(build(ROWS[9:14]))
print(json.dumps(out))
