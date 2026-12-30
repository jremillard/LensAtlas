"""Zoom lens, 11 elements, 39.02 to 102.02 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.2, 13.84, 8.746776),
    2: (8.78, 5.92, 30.511985),
    3: (13.93, 2.0, 49.725928),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-69.545, 1.5, 1.834),  # 1
        (45.086, 0.0, None),
        (45.086, 5.36, 1.58913),
        (-38.751, 0.1, None),
        (29.731, 3.28, 1.51633),  # 5
        (366.188, d6, None),
        (-24.887, 1.2, 1.83481),
        (20.863, 3.15, 1.80518),
        (-83.189, 6.54, None),
        (70.905, 6.37, 1.51821),  # 10
        (-11.989, 1.35, 1.80518),
        (-22.083, 0.1, None),
        (156.086, 2.0, 1.58913),
        (-35.469, d14, None),
        (-152.335, 2.99, 1.80518),  # 15
        (-26.975, 2.69, None),
        (-25.935, 1.3, 1.834),
        (243.658, 3.85, None),
        (-16.323, 1.4, 1.7725),
        (-62.877, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4978204A/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
