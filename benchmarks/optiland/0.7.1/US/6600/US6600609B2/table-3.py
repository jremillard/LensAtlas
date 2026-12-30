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
    (0.42627, 0.06501, 1.77621),  # 1
    (1.75415, 0.00667, None),
    (0.28596, 0.059, 1.49845),
    (0.83099, 0.02, None),
    (1.21351, 0.02276, 1.69416),  # 5
    (0.21402, 0.02294, None),
    (0.37332, 0.03333, 1.49845),
    (2.99691, 0.03333, None),
    (24.70927, 0.012, 1.6738),
    (0.16667, 0.02667, 1.83932),  # 10
    (0.26546, 0.23333, None),
    (0.883, 0.04176, 1.56433),
    (-0.4378, 0.03637, None),
    (-0.20982, 0.01333, 1.72538),
    (-1.22076, 0.00667, None),  # 15
    (-0.83509, 0.0689, 1.77621),
    (-0.24871, 0.4700547, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-3")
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
