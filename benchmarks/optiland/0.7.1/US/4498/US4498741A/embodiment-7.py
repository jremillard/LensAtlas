"""Zoom lens, 18 elements, 36.037 to 103.028 mm, f/3.5 to 4. Optiland 0.7.1.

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
    1: (2.0, 28.94, 1.99, 9.01, 54.997),
    2: (18.36, 16.816, 5.0, 6.0, 58.007),
    3: (35.5, 3.986, 9.0, 2.0, 62.007),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (92.178, 2.0, 1.80518),  # 1
        (55.258, 6.8, 1.62299),
        (626.009, 0.2, None),
        (77.22, 5.3, 1.62299),
        (138.991, d5, None),  # 5
        (130.208, 1.2, 1.7725),
        (22.668, 6.55, None),
        (-91.004, 2.8, 1.80518),
        (-48.131, 1.2, 1.7725),
        (173.421, 0.2, None),  # 10
        (38.169, 3.0, 1.80518),
        (61.321, d12, None),
        (70.33, 3.8, 1.62299),
        (-36.916, 1.0, 1.80518),
        (-52.865, 0.2, None),  # 15
        (29.748, 3.5, 1.62299),
        (81.902, d17, None),
        (149.3, 3.0, 1.71736),
        (-34.917, 1.2, 1.713),
        (59.961, 1.5, None),  # 20
        (-32.764, 1.0, 1.713),
        (113.669, d22, None),
        (-63.315, 5.5, 1.713),
        (-16.032, 1.0, 1.80518),
        (-26.0, 0.2, None),  # 25
        (-365.9, 1.0, 1.8061),
        (26.112, 7.5, 1.62299),
        (-60.828, 0.2, None),
        (41.996, 7.0, 1.62299),
        (94.554, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4498741A/embodiment-7")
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
