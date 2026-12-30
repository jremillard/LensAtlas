"""Zoom lens, 14 elements, 25.5 to 105 mm, f/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d24
    1: (0.1, 31.93, 39.35074),
    2: (6.64, 16.07, 52.85303),
    3: (45.2, 0.39, 68.52725),
}


def rows(d5, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (343.179, 4.0, 1.805),  # 1
        (87.924, 9.5, 1.691),
        (-412.177, 0.15, None),
        (72.251, 4.5, 1.804),
        (145.982, d5, None),  # 5
        (68.558, 2.0, 1.834),
        (19.481, 8.0, None),
        (-91.032, 2.0, 1.834),
        (41.216, 4.69, None),
        (40.739, 7.7, 1.762),  # 10
        (-19.592, 2.0, 1.834),
        (-689.714, d12, None),
        (35.503, 1.5, 1.805),
        (22.13, 6.5, 1.713),
        (-538.122, 0.15, None),  # 15
        (41.92, 4.0, 1.713),
        (526.965, 2.7, None),
        (-37.06, 1.5, 1.57),
        (47.131, 5.29, None),
        (-103.372, 4.0, 1.623),  # 20
        (-26.839, 6.33, None),
        (60.673, 10.0, 1.488),
        (-18.358, 1.8, 1.834),
        (-73.946, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4299454A/table-xii")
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
print(json.dumps(out))
