"""Wide-angle lens, 9 elements, 100 mm, f/1.4. Optiland 0.7.1.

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
    (473.112, 15.96, 1.6223),  # 1
    (155.514, 108.65, None),
    (-642.428, 47.93, 1.80518),
    (-299.3, 49.98, None),
    (536.562, 35.54, 1.618),  # 5
    (113.59, 132.26, None),
    (219.348, 61.4, 1.70154),
    (-190.279, 14.0, 1.71736),
    (-568.478, 25.52, None),
    (845.859, 48.65, 1.6583),  # 10
    (-260.729, 16.5, None),
    (-171.576, 13.51, 1.80518),
    (216.668, 18.85, None),
    (807.545, 37.74, 1.6779),
    (-200.434, 1.23, None),  # 15
    (276.116, 37.45, 1.744),
    (-827.598, 179.381, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4421390A/example-2")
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
out["fg1"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
