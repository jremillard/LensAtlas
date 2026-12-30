"""Camera lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (187.01, 17.69, 1.60311),  # 1
    (789.96, 0.61, None),
    (176.1, 5.72, 1.62004),
    (47.101, 19.57, None),
    (139.77, 9.28, 1.63636),  # 5
    (380.28, 5.52, None),
    (495.58, 3.68, 1.6968),
    (53.296, 9.68, None),
    (98.962, 52.47, 1.7552),
    (-305.7, 8.99, None),  # 10
    (808.23, 3.68, 1.6172),
    (102.01, 17.9, 1.713),
    (-80.863, 4.45, None),
    (-91.034, 4.09, 1.80518),
    (161.11, 3.85, None),  # 15
    (-334.36, 10.83, 1.713),
    (-78.922, 0.41, None),
    (-553.61, 10.46, 1.713),
    (-127.5, 152.739305, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4291951A/embodiment-2")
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
