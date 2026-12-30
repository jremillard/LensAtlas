"""Studio camera lens, wide angle, 13 elements, 26.924 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d14, d20, d22
    1: (8.4582, 3.56616, 3.67792),
    2: (6.74878, 4.31546, 4.63804),
}


def rows(d14, d20, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (544.73094, 16.51, 1.548),  # 1
        (69.27596, 19.32686, None),
        (180.52796, 8.89, 1.734),
        (68.79844, 7.66064, None),
        (322.33108, 8.89, 1.734),  # 5
        (84.79282, 22.94128, None),
        (-164.21862, 6.74878, 1.717),
        (59.51728, 33.3756, 1.691),
        (-95.35668, 7.19328, None),
        (116.8527, 20.3962, 1.689),  # 10
        (-151.53894, 0.508, None),
        (49.79924, 7.62, 1.487),
        (34.94024, 77.79004, None),
        (INF, d14, None),
        (92.95892, 4.04876, 1.653),  # 15
        (35.32886, 2.62382, None),
        (389.98906, 7.29742, 1.487),
        (-18.72234, 4.04876, 1.653),
        (37.62756, 12.7, 1.691),
        (-44.11472, d20, None),  # 20
        (152.35174, 11.557, 1.62),
        (-59.87288, d22, None),
        (INF, 38.1, 1.517),
        (INF, 25.4, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249805A/table-6")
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
print(json.dumps(out))
