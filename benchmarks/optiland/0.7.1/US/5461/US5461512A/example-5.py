"""Zoom lens, 7 elements, 25.75 to 72.76 mm, f/4.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d10, d14
    1: (14.774, 9.393, 11.347, 7.04),
    2: (10.511, 9.55, 5.519, 25.22),
    3: (8.606, 7.473, 1.099, 57.12),
}


def rows(d2, d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (28.2283, 1.3, 1.71616),  # 1
        (13.7289, d2, None),
        (22.5046, 2.884, 1.57835),
        (127.293, d4, None),
        (INF, 4.548, None),  # 5
        (-39.3727, 2.342, 1.48914),
        (-20.0532, 0.2, None),
        (37.8954, 5.721, 1.48914),
        (-10.5998, 1.0, 1.76167),
        (-20.0815, d10, None),  # 10
        (-22.7888, 4.513, 1.81265),
        (-16.1794, 4.079, None),
        (-14.4274, 1.3, 1.71616),
        (115.109, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5461512A/example-5")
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
out["fg_1"] = focal_length(build(table[0:2]))
out["fg_2"] = focal_length(build(table[2:4]))
out["fg_3"] = focal_length(build(table[5:10]))
out["fg_4"] = focal_length(build(table[10:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
