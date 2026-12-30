"""Camera lens, 13 elements, 17.34 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius, thickness, index
    (38.166, 2.3, 1.804),  # 1
    (20.917, 6.27, None),
    (44.249, 2.2, 1.804),
    (22.445, 7.87, None),
    (44.082, 6.21, 1.834),  # 5
    (-92.683, 0.1, None),
    (29.496, 1.5, 1.62),
    (11.914, 3.51, None),
    (101.696, 1.2, 1.804),
    (15.113, 13.2, 1.487),  # 10
    (-15.113, 1.51, None),
    (-20.223, 1.2, 1.64),
    (11.526, 4.4, 1.62),
    (-46.994, 1.5, None),
    (21.805, 7.24, 1.613),  # 15
    (-49.501, 4.77, 1.805),
    (33.405, 2.0, None),
    (-186.36, 1.2, 1.805),
    (23.403, 5.06, 1.569),
    (-19.553, 0.1, None),  # 20
    (674.33, 2.86, 1.804),
    (-42.191, 39.6, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4116536A/table-i")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
