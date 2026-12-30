"""Wide-angle lens with attachment, 11 elements, 21.638 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (78.609, 3.0, 1.8061),  # 1
    (23.594, 7.43, None),
    (74.332, 4.6, 1.8052),
    (-175.707, 2.0, 1.72),
    (37.399, 1.74, None),  # 5
    (24.504, 9.34, 1.5168),
    (-100.06, 1.0, None),
    (61.85, 3.08, 1.564),
    (525.96, 0.2, None),
    (43.704, 2.0, 1.658),  # 10
    (10.686, 13.51, None),
    (27.96, 5.0, 1.723),
    (-88.64, 1.38, None),
    (-51.1, 4.0, 1.613),
    (-19.674, 4.22, None),  # 15
    (-15.412, 1.5, 1.785),
    (56.41, 0.85, None),
    (-71.028, 2.6, 1.72),
    (-17.375, 0.2, None),
    (-239.3, 2.46, 1.697),  # 20
    (-26.573, 39.11169, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4367928A/table-i-with-table-v")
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
out["fg2"] = focal_length(build(ROWS[2:5]))
out["fg3"] = focal_length(build(ROWS[5:7]))
print(json.dumps(out))
