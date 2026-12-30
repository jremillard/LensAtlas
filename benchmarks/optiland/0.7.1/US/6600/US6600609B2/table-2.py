"""Telephoto lens, 9 elements, 1 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.39957, 0.07559, 1.77621),  # 1
    (1.40095, 0.00667, None),
    (0.27081, 0.06703, 1.49845),
    (0.77805, 0.02, None),
    (1.06317, 0.02305, 1.69416),  # 5
    (0.1904, 0.02756, None),
    (0.34394, 0.03334, 1.49845),
    (2.07266, 0.03334, None),
    (6.50174, 0.012, 1.6738),
    (0.1667, 0.02667, 1.83932),  # 10
    (0.25806, 0.22238, None),
    (0.85421, 0.04001, 1.56433),
    (-0.36656, 0.02444, None),
    (-0.21082, 0.02547, 1.72538),
    (-1.34158, 0.00667, None),  # 15
    (-0.78424, 0.07804, 1.77621),
    (-0.2551, 0.435037, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-2")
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
out["f1"] = focal_length(build(ROWS[0:8]))
out["f2"] = focal_length(build(ROWS[8:11]))
out["f3"] = focal_length(build(ROWS[11:17]))
print(json.dumps(out))
