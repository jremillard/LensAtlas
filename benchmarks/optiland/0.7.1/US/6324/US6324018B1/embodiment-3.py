"""Zoom lens, 15 elements, 28.955 to 174.018 mm, f/4.34 to 7.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d30
    1: (0.901, 18.241, 7.632, 37.183368),
    2: (22.387, 7.694, 2.329, 64.866587),
    3: (37.385, 1.3, 0.9, 82.187319),
}


def rows(d5, d13, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (94.057, 2.8, 1.84666),  # 1
        (58.098, 8.5, 1.48749),
        (-294.72, 0.1, None),
        (46.553, 5.15, 1.48749),
        (167.69, d5, None),  # 5
        (89.219, 1.65, 1.7725),
        (15.159, 5.05, None),
        (-47.99, 1.3, 1.7725),
        (32.861, 0.1, None),
        (25.281, 3.7, 1.84666),  # 10
        (-71.756, 1.25, None),
        (-24.087, 1.3, 1.7725),
        (-135.22, d13, None),
        (INF, 0.65, None),
        (33.434, 2.8, 1.497),  # 15
        (-43.022, 0.12, None),
        (55.838, 2.1, 1.48749),
        (-116.552, 3.21, None),
        (-26.542, 1.25, 1.84666),
        (-50.224, d20, None),  # 20
        (37.002, 3.7, 1.48749),
        (322.727, 7.151, None),
        (613.899, 1.65, 1.741),
        (39.776, 0.891, None),
        (97.09, 3.8, 1.51633),  # 25
        (-30.282, 0.15, None),
        (43.894, 4.3, 1.53172),
        (-42.235, 1.961, None),
        (-22.71, 1.5, 1.79952),
        (-151.448, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6324018B1/embodiment-3")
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
