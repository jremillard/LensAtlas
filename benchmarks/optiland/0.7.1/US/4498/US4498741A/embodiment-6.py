"""Zoom lens, 18 elements, 36.104 to 102.939 mm, f/3.5 to 4. Optiland 0.7.1.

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
    1: (2.0, 21.942, 2.0, 7.7, 59.06),
    2: (20.739, 13.479, 4.2, 5.5, 62.344),
    3: (35.943, 4.5, 7.0, 2.7, 65.703),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (182.98, 2.0, 1.80518),  # 1
        (78.165, 7.0, 1.62299),
        (-298.992, 0.2, None),
        (50.294, 5.0, 1.62299),
        (84.902, d5, None),  # 5
        (259.037, 1.2, 1.713),
        (18.729, 6.3, None),
        (-107.291, 2.5, 1.80518),
        (-41.214, 1.0, 1.7725),
        (93.742, 0.2, None),  # 10
        (30.285, 3.0, 1.80518),
        (48.098, d12, None),
        (68.554, 4.75, 1.58913),
        (-19.405, 1.0, 1.80518),
        (-31.374, 0.2, None),  # 15
        (25.09, 3.4, 1.58913),
        (59.894, d17, None),
        (141.604, 4.0, 1.71736),
        (-17.954, 1.0, 1.7725),
        (45.679, 2.0, None),  # 20
        (-33.608, 1.0, 1.713),
        (205.992, d22, None),
        (-121.883, 5.0, 1.713),
        (-16.36, 1.0, 1.80518),
        (-26.104, 0.2, None),  # 25
        (-95.437, 1.0, 1.8061),
        (27.014, 7.5, 1.59183),
        (-49.27, 0.2, None),
        (45.071, 4.3, 1.58913),
        (258.896, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4498741A/embodiment-6")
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
out["fg3"] = focal_length(build(table[12:17]))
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
