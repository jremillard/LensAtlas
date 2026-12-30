"""Zoom lens, 10 elements, 28.8 to 48.9 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d20
    1: (26.35, 38.035),
    2: (11.42, 45.582),
    3: (4.43, 51.579),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (99.2, 3.5, 1.58913),  # 1
        (-408.0, 0.1, None),
        (178.938, 1.7, 1.8061),
        (18.0, 6.02, None),
        (245.958, 1.5, 1.63854),  # 5
        (53.7, 0.1, None),
        (25.294, 3.18, 1.80518),
        (60.5, d8, None),
        (56.177, 1.94, 1.7725),
        (-123.98, 0.1, None),  # 10
        (17.541, 2.0, 1.7725),
        (53.2, 0.77, None),
        (40.04, 1.48, 1.51633),
        (31.9, 1.87, None),
        (-85.725, 2.69, 1.80518),  # 15
        (17.608, 2.22, None),
        (158.0, 2.8, 1.56013),
        (-23.537, 0.1, None),
        (-94.05, 2.0, 1.51633),
        (-45.2, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4142779A/example-3")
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
