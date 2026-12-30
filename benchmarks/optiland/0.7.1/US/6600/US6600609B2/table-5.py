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
    (0.41608, 0.07088, 1.77621),  # 1
    (2.84793, 0.00133, None),
    (0.30277, 0.05333, 1.49845),
    (0.85835, 0.01148, None),
    (1.77077, 0.02, 1.69416),  # 5
    (0.23239, 0.02531, None),
    (0.42436, 0.03333, 1.49845),
    (2.15612, 0.03333, None),
    (-11.3975, 0.012, 1.6738),
    (0.16666, 0.02667, 1.83932),  # 10
    (0.27954, 0.24069, None),
    (0.77171, 0.04, 1.56433),
    (-0.49975, 0.03397, None),
    (-0.21751, 0.01333, 1.72538),
    (-2.07488, 0.00667, None),  # 15
    (-1.18462, 0.06049, 1.77621),
    (-0.25516, 0.5224907, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-5")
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
