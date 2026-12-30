"""Zoom lens, 10 elements, 28.781 to 49 mm, f/3.5 to 4.5. Optiland 0.7.1.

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
    1: (27.37, 40.482),
    2: (11.797, 49.083),
    3: (4.46, 55.984),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (89.072, 3.5, 1.58913),  # 1
        (-3054.716, 0.1, None),
        (107.95, 1.7, 1.8061),
        (19.03, 6.76, None),
        (-230.929, 1.5, 1.64),  # 5
        (65.867, 2.79, None),
        (32.889, 3.18, 1.80518),
        (88.2, d8, None),
        (77.394, 1.94, 1.7725),
        (-105.52, 0.1, None),  # 10
        (21.38, 2.0, 1.7725),
        (40.674, 3.37, None),
        (37.468, 2.0, 1.51633),
        (87.373, 1.65, None),
        (-69.12, 3.54, 1.80518),  # 15
        (21.58, 2.44, None),
        (251.725, 3.0, 1.56013),
        (-26.946, 0.1, None),
        (-418.582, 2.0, 1.51633),
        (-54.0, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4142779A/example-2")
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
