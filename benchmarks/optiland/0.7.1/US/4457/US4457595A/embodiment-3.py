"""Telephoto lens, 11 elements, 98.2672 to 100.0338 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d19
    1: (14.7204, 3.8581, 16.4049, 33.81401),
    2: (16.1043, 4.6829, 13.372, 34.64007),
    3: (19.7658, 5.92, 7.2363, 35.87197),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (69.3417, 7.4227, 1.60311),  # 1
        (-291.6597, 0.2021, None),
        (46.8848, 6.8041, 1.497),
        (190.0616, 2.8866, None),
        (-498.7464, 3.299, 1.64769),  # 5
        (43.0165, 2.4739, None),
        (55.7931, 5.3608, 1.497),
        (-2099.0, d8, None),
        (-87.557, 3.5876, 1.8044),
        (-44.4242, 2.8866, 1.51633),  # 10
        (60.3373, d11, None),
        (2187.0425, 3.5052, 1.7495),
        (-51.3497, 2.4742, 1.51454),
        (31.5584, d14, None),
        (50.3768, 3.299, 1.7725),  # 15
        (-52.4982, 1.2545, None),
        (-45.4461, 1.2371, 1.60342),
        (29.4799, 2.8866, 1.58913),
        (-183.9024, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4457595A/embodiment-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg5"] = focal_length(build(table[8:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
