"""Zoom lens, 12 elements, 80 to 200 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (2.602, 51.7, 24.771, 40.057696),
    2: (49.422, 26.918, 2.733, 40.057762),
    3: (68.15, 2.137, 8.787, 40.057135),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (208.0, 7.0, 1.56384),  # 1
        (-670.997, 0.5, None),
        (270.0, 8.8, 1.58913),
        (-189.0, 3.1, 1.80518),
        (-1224.803, d5, None),  # 5
        (-400.0, 5.45, 1.7552),
        (-62.67, 1.45, 1.5168),
        (83.1, 7.5, None),
        (-63.1, 1.75, 1.58913),
        (232.646, d10, None),  # 10
        (230.0, 7.0, 1.6583),
        (-47.5, 1.45, 1.79504),
        (-119.067, d13, None),
        (42.65, 7.5, 1.67025),
        (227.085, 4.3, None),  # 15
        (-525.0, 2.5, 1.80518),
        (362.749, 50.2, None),
        (-24.1, 2.4, 1.713),
        (-42.323, 0.4, None),
        (88.0, 4.3, 1.77279),  # 20
        (-653.578, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4223981A/embodiment-2")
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
