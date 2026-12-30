"""Camera lens, 8 elements, 100 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (264.57, 15.21, 1.51633),  # 1
    (2056.82, 0.41, None),
    (92.9, 4.97, 1.51633),
    (42.1, 22.37, None),
    (157.49, 5.21, 1.51633),  # 5
    (40.58, 14.59, None),
    (125.82, 33.51, 1.80518),
    (-315.39, 11.17, None),
    (2718.88, 15.01, 1.51633),
    (-58.89, 0.57, None),  # 10
    (-109.37, 10.22, 1.80518),
    (138.24, 11.61, None),
    (-442.94, 14.05, 1.51633),
    (-74.18, 0.41, None),
    (662.76, 16.34, 1.51633),  # 15
    (-105.61, 163.430839, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4217034A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
