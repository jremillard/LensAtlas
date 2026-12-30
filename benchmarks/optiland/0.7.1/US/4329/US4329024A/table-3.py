"""Night vision lens, 10 elements, 100 mm, f/1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (188.652, 6.31, 1.56384),  # 1
    (645.671, 0.311, None),
    (127.144, 16.441, 1.56384),
    (-184.426, 3.553, 1.6727),
    (390.435, 0.311, None),  # 5
    (94.296, 14.043, 1.53996),
    (-269.735, 3.553, 1.55115),
    (110.783, 89.452, None),
    (31.68, 6.155, 1.56384),
    (-81.804, 2.211, 1.69895),  # 10
    (-198.95, 0.76, None),
    (INF, 1.141, None),
    (INF, 1.863, 1.54739),
    (INF, 19.404, 1.69895),
    (INF, 1.261, None),  # 15
    (-63.735, 1.894, 1.69895),
    (58.073, 4.963, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329024A/table-3")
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
