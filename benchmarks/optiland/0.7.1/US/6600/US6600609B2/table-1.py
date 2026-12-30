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
    (0.42343, 0.07107, 1.77621),  # 1
    (3.85964, 0.0016, None),
    (0.30558, 0.054, 1.49845),
    (0.94549, 0.00973, None),
    (2.15041, 0.02033, 1.69416),  # 5
    (0.23598, 0.02393, None),
    (0.42167, 0.03333, 1.49845),
    (1.928, 0.03327, None),
    (-7.90178, 0.012, 1.6738),
    (0.1667, 0.02667, 1.83932),  # 10
    (0.27822, 0.25294, None),
    (0.80694, 0.04, 1.56433),
    (-0.49884, 0.03713, None),
    (-0.22037, 0.01333, 1.72538),
    (-2.21253, 0.0032, None),  # 15
    (-1.32331, 0.06347, 1.77621),
    (-0.25914, 0.5139647, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-1")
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
