"""Zoom lens, 12 elements, 15.064 to 43.633 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

POSITIONS = {  # d5, d11, d13, d23
    1: (2.121, 19.309, 5.094, 12.235),
    2: (12.687, 12.856, 0.981, 12.235),
    3: (18.896, 1.874, 5.754, 12.235),
}


def rows(d5, d11, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (143.352, 1.0, 1.5914),  # 1
        (29.984, 11.0, 1.4911),
        (-102.25, 0.1, None),
        (30.133, 6.0, 1.4911),
        (220.269, d5, None),  # 5
        (474.308, 1.0, 1.4911),
        (13.889, 4.0, None),
        (-28.403, 1.0, 1.4911),
        (12.398, 0.5, None),
        (13.414, 3.0, 1.7552),  # 10
        (28.697, d11, None),
        (75.831, 2.2, 1.4911),
        (-35.035, d13, None),
        (INF, 7.5, 1.575),
        (INF, 5.9, None),  # 15
        (11.209, 5.2, 1.5186),
        (-55.549, 2.13, None),
        (-19.228, 4.8, 1.5914),
        (9.657, 2.45, None),
        (36.745, 4.3, 1.4911),  # 20
        (-29.73, 0.2, None),
        (14.651, 6.0, 1.4911),
        (-34.011, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653872A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
