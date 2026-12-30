"""Camera lens, 13 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (256.3, 6.5, 1.6031),  # 1
    (121.6, 47.4, None),
    (253.9, 14.1, 1.741),
    (125.8, 57.4, None),
    (783.8, 22.9, 1.6258),  # 5
    (-430.9, 6.1, None),
    (211.3, 9.3, 1.816),
    (119.7, 16.4, None),
    (277.8, 8.1, 1.5473),
    (119.3, 43.2, 1.72),  # 10
    (-100.4, 12.6, 1.5613),
    (5113.5, 0.5, None),
    (89.6, 8.1, 1.6968),
    (47.6, 20.5, None),
    (INF, 4.3, 1.5168),  # 15
    (INF, 0.0, None),
    (455.8, 10.3, 1.8051),
    (-249.8, 9.9, None),
    (-834.6, 57.2, 1.4645),
    (-66.9, 0.5, None),  # 20
    (-201.9, 5.4, 1.8051),
    (157.9, 11.1, None),
    (-1167.6, 25.5, 1.4645),
    (-95.6, 0.5, None),
    (10629.3, 18.9, 1.6204),  # 25
    (-209.0, 197.8712, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3966306A/table-1")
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
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
