"""Zoom lens, 14 elements, 6.18 to 87.5 mm, f/1.2 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (0.83, 43.27, 3.72, 0.0),
    2: (32.01, 5.94, 9.86, 0.0),
    3: (41.36, 5.68, 0.78, 0.0),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (128.547, 2.0, 1.80518),  # 1
        (52.445, 10.7, 1.62041),
        (-176.3, 0.1, None),
        (43.58, 5.2, 1.6968),
        (95.9, d5, None),  # 5
        (48.884, 1.2, 1.804),
        (14.266, 5.88, None),
        (-18.093, 1.2, 1.6968),
        (18.093, 3.0, 1.84666),
        (330.0, d10, None),  # 10
        (-25.97, 1.2, 1.6968),
        (-166.077, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),
        (INF, 2.8, None),  # 15
        (83.62, 5.4, 1.72916),
        (-27.09, 0.1, None),
        (33.696, 3.7, 1.62041),
        (-115.546, 2.42, None),
        (-24.9, 1.2, 1.84666),  # 20
        (-196.875, 0.1, None),
        (22.78, 3.6, 1.58913),
        (84.318, 9.18, None),
        (45.2, 2.8, 1.62041),
        (-60.5, 0.1, None),  # 25
        (19.823, 1.2, 1.834),
        (9.066, 1.43, None),
        (14.0, 3.0, 1.56384),
        (-123.305, 9.68, None),
        (INF, 3.5, 1.49782),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786943A/embodiment-1")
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
