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
    (0.47936, 0.06913, 1.79982),  # 1
    (1.026, 0.00133, None),
    (0.31759, 0.09334, 1.73243),
    (0.53385, 0.02333, 1.80757),
    (0.21528, 0.04257, None),  # 5
    (0.33471, 0.06667, 1.56155),
    (1.63423, 0.03939, None),
    (6.40146, 0.014, 1.59143),
    (0.14435, 0.0458, 1.62409),
    (0.25343, 0.20772, None),  # 10
    (2.13582, 0.06667, 1.56433),
    (-0.30838, 0.03527, None),
    (-0.19677, 0.03334, 1.76894),
    (-29.6051, 0.08, 1.80403),
    (-0.25649, 0.4000105, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6600609B2/table-6")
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
