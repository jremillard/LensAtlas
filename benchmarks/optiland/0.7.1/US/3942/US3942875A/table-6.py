"""Camera lens, 7 elements, 135 mm, f/2. Optiland 0.7.1.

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
    (51.645, 14.1, 1.60729),  # 1
    (INF, 0.369, None),
    (50.03, 11.841, 1.5168),
    (100.33, 5.017, None),
    (-233.12, 4.05, 1.80518),  # 5
    (46.807, 26.491, None),
    (126.394, 5.684, 1.71736),
    (-59.478, 6.934, None),
    (-37.419, 3.645, 1.64769),
    (-338.4, 1.16, None),  # 10
    (-144.915, 4.725, 1.80518),
    (-70.159, 3.921, None),
    (-70.863, 2.16, 1.71736),
    (-149.48, 39.92, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3942875A/table-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_corr"] = focal_length(build(ROWS[10:14]))
print(json.dumps(out))
