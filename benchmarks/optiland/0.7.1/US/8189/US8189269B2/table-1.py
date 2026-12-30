"""Zoom lens, 15 elements, 206 to 485 mm, f/4.32 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d16, d21, d26
    1: (55.157, 27.858, 2.0, 40.31, 46.99865),
    2: (89.322, 18.494, 13.901, 28.209, 56.460329),
    3: (129.916, 11.795, 23.749, 2.0, 79.637199),
}


def rows(d5, d12, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (244.8444, 3.0, 1.882997),  # 1
        (120.3763, 9.4429, 1.49782),
        (4664.1553, 0.2, None),
        (138.3751, 9.2119, 1.49782),
        (-1043.5032, d5, None),  # 5
        (-110.9315, 2.5157, 1.592701),
        (-64.2071, 2.0, None),
        (-76.261, 1.7, 1.882997),
        (68.4216, 3.2379, 1.84666),
        (937.4312, 12.7829, None),  # 10
        (-34.6687, 1.7, 1.5168),
        (-42.0244, d12, None),
        (828.7768, 8.8325, 1.58313),
        (-48.2695, 2.0, 1.84666),
        (-61.3129, 0.2, None),  # 15
        (INF, d16, None),
        (146.1734, 2.4455, 1.48749),
        (325.8486, 0.2, None),
        (79.1135, 7.4196, 1.49782),
        (-80.6498, 2.0, 1.882997),  # 20
        (-280.2533, d21, None),
        (52.9598, 1.2, 1.882997),
        (31.837, 23.9607, None),
        (-199.9571, 1.2, 1.834807),
        (26.7474, 6.9869, 1.90366),  # 25
        (346.7584, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8189269B2/table-1")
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
