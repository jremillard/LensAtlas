"""Telephoto lens, 9 elements, 1 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.51139, 0.06001, 1.78287),  # 1
    (2.40931, 0.00667, None),
    (0.23958, 0.09334, 1.49845),
    (0.75431, 0.02333, 1.66922),
    (0.18166, 0.04, None),  # 5
    (0.30732, 0.04, 1.49845),
    (0.69148, 0.03334, None),
    (5.43649, 0.012, 1.72233),
    (0.11616, 0.04, 1.75345),
    (0.28341, 0.17712, None),  # 10
    (0.91775, 0.06667, 1.56433),
    (-0.34185, 0.01253, None),
    (-0.19603, 0.03334, 1.80263),
    (-1.37203, 0.08001, 1.80811),
    (-0.25291, 0.4627136, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-7")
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
out["f1"] = focal_length(build(ROWS[0:7]))
out["f2"] = focal_length(build(ROWS[7:10]))
out["f3"] = focal_length(build(ROWS[10:15]))
print(json.dumps(out))
