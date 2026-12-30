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
    (0.41208, 0.06629, 1.77621),  # 1
    (2.07738, 0.00133, None),
    (0.29562, 0.05582, 1.49845),
    (0.78497, 0.01749, None),
    (1.45773, 0.0229, 1.69416),  # 5
    (0.2221, 0.02216, None),
    (0.37232, 0.03333, 1.49845),
    (3.88883, 0.03333, None),
    (13.44195, 0.012, 1.6738),
    (0.16667, 0.02667, 1.83932),  # 10
    (0.25987, 0.2439, None),
    (0.90412, 0.04, 1.56433),
    (-0.46216, 0.03862, None),
    (-0.21283, 0.01333, 1.72538),
    (-1.06614, 0.00667, None),  # 15
    (-0.77423, 0.06443, 1.77621),
    (-0.24987, 0.4613318, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-4")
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
