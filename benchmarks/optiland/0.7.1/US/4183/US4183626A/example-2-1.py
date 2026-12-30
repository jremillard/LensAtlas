"""Telephoto lens, 8 elements, 1000 mm, f/8. Optiland 0.7.1.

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
    (571.386, 14.063, 1.55671),  # 1
    (-10616.463, 0.938, None),
    (357.565, 22.97, 1.60311),
    (-575.682, 11.016, 1.55115),
    (407.93, 0.938, None),  # 5
    (265.88, 21.008, 1.60311),
    (-740.998, 10.313, 1.55115),
    (370.893, 75.111, None),
    (-2797.902, 12.188, 1.60311),
    (-215.891, 8.907, 1.6134),  # 10
    (219.566, 193.549, None),
    (-3839.145, 14.063, 1.75693),
    (-628.03, 559.553, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183626A/example-2-1")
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
