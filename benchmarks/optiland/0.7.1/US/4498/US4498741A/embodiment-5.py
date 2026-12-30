"""Zoom lens, 18 elements, 35.883 to 132.932 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (2.0, 33.149, 2.0, 9.0, 59.917),
    2: (21.875, 15.509, 5.5, 5.5, 67.297),
    3: (36.693, 3.0, 9.0, 2.0, 70.48),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (79.807, 2.0, 1.80518),  # 1
        (49.15, 10.0, 1.62299),
        (2402.421, 0.2, None),
        (84.472, 5.0, 1.62299),
        (149.339, d5, None),  # 5
        (515.057, 1.2, 1.7725),
        (23.383, 6.55, None),
        (-97.957, 2.8, 1.80518),
        (-48.976, 1.2, 1.7725),
        (111.808, 0.2, None),  # 10
        (40.421, 3.0, 1.80518),
        (81.902, d12, None),
        (77.746, 3.8, 1.62299),
        (-32.635, 1.0, 1.80518),
        (-48.929, 0.2, None),  # 15
        (26.561, 4.0, 1.51633),
        (78.257, d17, None),
        (89.883, 3.0, 1.71736),
        (-27.834, 1.2, 1.713),
        (53.655, 1.5, None),  # 20
        (-32.823, 1.0, 1.7725),
        (82.977, d22, None),
        (-113.128, 5.5, 1.713),
        (-16.331, 1.0, 1.80518),
        (-26.955, 0.2, None),  # 25
        (-564.041, 1.0, 1.8061),
        (26.471, 7.5, 1.62299),
        (-68.614, 0.2, None),
        (41.394, 4.0, 1.62299),
        (73.597, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4498741A/embodiment-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:12]))
out["fg4"] = focal_length(build(table[17:22]))
out["fg5"] = focal_length(build(table[22:30]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
