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
    (470.236, 15.97, 1.6223),  # 1
    (155.922, 104.44, None),
    (-649.982, 49.95, 1.80518),
    (-297.714, 49.15, None),
    (535.971, 36.86, 1.618),  # 5
    (113.778, 131.96, None),
    (217.689, 86.01, 1.70154),
    (-190.178, 14.01, 1.71736),
    (-565.632, 15.36, None),
    (841.143, 44.6, 1.6583),  # 10
    (-260.312, 16.46, None),
    (-172.018, 13.52, 1.80518),
    (218.193, 20.89, None),
    (801.641, 38.09, 1.6779),
    (-200.659, 1.23, None),  # 15
    (276.716, 37.6, 1.744),
    (-880.978, 179.002, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4421390A/example-1")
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
