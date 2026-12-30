"""Telephoto lens, 11 elements, 98.5827 to 100.0148 mm. Optiland 0.7.1.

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
    1: (16.1901, 3.5167, 15.4577, 35.46397),
    2: (17.6499, 4.3414, 12.3489, 36.29057),
    3: (21.4322, 6.8157, 5.268, 37.15627),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (83.1647, 6.8041, 1.60311),  # 1
        (-279.9293, 0.2058, None),
        (47.5582, 7.4227, 1.497),
        (172.7366, 2.8866, None),
        (-543.0752, 3.299, 1.64769),  # 5
        (47.8211, 2.4743, None),
        (58.421, 5.3608, 1.497),
        (-415.0663, d8, None),
        (-80.3192, 3.5876, 1.7495),
        (-42.4378, 2.8866, 1.51633),  # 10
        (53.9175, d11, None),
        (580.1772, 3.5052, 1.7859),
        (-53.8577, 2.4742, 1.51823),
        (34.0644, d14, None),
        (54.0398, 3.299, 1.7725),  # 15
        (-44.9532, 1.2538, None),
        (-39.7583, 1.2371, 1.60342),
        (32.3847, 2.8866, 1.58913),
        (-187.5967, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4457595A/embodiment-2")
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
