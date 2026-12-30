"""Zoom lens, 15 elements, 28.958 to 173.982 mm, f/4.46 to 7.19. Optiland 0.7.1.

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
    1: (0.869, 18.24, 8.338, 37.181203),
    2: (19.191, 7.042, 2.416, 72.18609),
    3: (38.753, 1.2, 0.7, 80.691687),
}


def rows(d5, d13, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (93.155, 2.8, 1.84666),  # 1
        (57.825, 8.7, 1.48749),
        (-342.981, 0.2, None),
        (47.599, 4.85, 1.48749),
        (184.187, d5, None),  # 5
        (80.819, 1.65, 1.7725),
        (15.682, 5.05, None),
        (-56.407, 1.3, 1.7725),
        (27.582, 0.2, None),
        (23.611, 3.75, 1.84666),  # 10
        (-91.859, 1.25, None),
        (-24.112, 1.3, 1.741),
        (-167.738, d13, None),
        (INF, 0.65, None),
        (34.059, 2.8, 1.497),  # 15
        (-39.784, 0.2, None),
        (51.563, 2.1, 1.48749),
        (-96.456, 2.557, None),
        (-29.599, 1.25, 1.80518),
        (-81.881, d20, None),  # 20
        (34.353, 3.5, 1.56384),
        (283.363, 7.777, None),
        (-64.167, 1.65, 1.72916),
        (41.187, 0.677, None),
        (86.31, 3.7, 1.51633),  # 25
        (-25.043, 0.15, None),
        (46.002, 4.2, 1.51742),
        (-69.503, 2.999, None),
        (-20.959, 1.5, 1.8044),
        (-40.119, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6324018B1/embodiment-4")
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
