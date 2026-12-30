"""Telephoto lens, 11 elements, 98.7274 to 100.1402 mm. Optiland 0.7.1.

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
    1: (14.4594, 4.9616, 14.8416, 35.46343),
    2: (15.8887, 5.7852, 11.7612, 36.29038),
    3: (19.8499, 7.0214, 5.7373, 37.1374),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (84.4449, 5.7732, 1.60311),  # 1
        (-274.921, 0.2058, None),
        (46.2913, 8.2474, 1.497),
        (318.5034, 2.8866, None),
        (-735.4117, 3.299, 1.64769),  # 5
        (43.7536, 1.2367, None),
        (52.4491, 6.1856, 1.497),
        (584.2215, d8, None),
        (-78.4683, 2.8866, 1.7859),
        (-41.7171, 2.8866, 1.51823),  # 10
        (51.8208, d11, None),
        (433.999, 3.299, 1.7495),
        (-55.2372, 2.4742, 1.51633),
        (33.7825, d14, None),
        (56.4859, 3.299, 1.7725),  # 15
        (-47.7808, 1.2538, None),
        (-42.325, 1.2371, 1.60342),
        (29.2522, 2.8866, 1.58913),
        (-127.8522, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4457595A/embodiment-1")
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
