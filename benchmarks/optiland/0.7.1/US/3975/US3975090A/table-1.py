"""Camera lens, 9 elements, 28.7 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (38.387, 2.435, 1.5168),  # 1
    (18.755, 8.5083, None),
    (-119.389, 7.167, 1.7995),
    (-52.877, 4.0, None),
    (18.178, 2.18, 1.5831),  # 5
    (12.456, 9.369, None),
    (49.0379, 2.159, 1.8306),
    (-123.776, 2.581, None),
    (-22.141, 6.0, 1.747),
    (-109.562, 5.774, 1.762),  # 10
    (-21.131, 0.135, None),
    (55.725, 2.454, 1.8467),
    (26.386, 2.239, None),
    (76.751, 6.0, 1.8042),
    (-22.374, 1.5, 1.8052),  # 15
    (-54.363, 39.07668, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3975090A/table-1")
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
out["f_a"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
