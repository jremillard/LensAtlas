"""Zoom lens, 12 elements, 51.5 to 195 mm, f/2.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (2.822, 47.717, 4.906, 38.70899),
    2: (12.015, 30.486, 1.699, 50.04506),
    3: (25.282, 15.603, 0.788, 52.6802),
    4: (29.739, 2.0, 0.5, 62.34825),
}


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (311.481, 2.0, 1.847),  # 1
        (68.476, 9.718, 1.589),
        (-108.672, 0.2, None),
        (50.06, 4.222, 1.69),
        (84.784, d5, None),  # 5
        (508.164, 5.563, 1.847),
        (-47.257, 2.0, 1.696),
        (41.931, 5.239, None),
        (-38.143, 1.5, 1.711),
        (INF, d10, None),  # 10
        (59.518, 7.648, 1.571),
        (-30.945, 1.5, 1.831),
        (-106.827, d13, None),
        (22.295, 7.351, 1.487),
        (85.618, 18.021, None),  # 15
        (54.725, 5.731, 1.631),
        (-16.627, 1.5, 1.806),
        (-68.855, 2.363, None),
        (-19.62, 1.5, 1.806),
        (-53.856, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4462664A/table-viii")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
