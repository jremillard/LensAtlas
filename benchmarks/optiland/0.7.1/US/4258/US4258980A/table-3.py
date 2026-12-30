"""Camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.552, 0.144, 1.517),  # 1
    (8.704, 0.007, None),
    (1.233, 0.07, 1.667),
    (0.434, 0.29, None),
    (1.782, 0.056, 1.487),  # 5
    (0.754, 0.148, None),
    (0.828, 0.193, 1.757),
    (3.553, 0.133, None),
    (3.592, 0.193, 1.643),
    (-0.771, 0.082, None),  # 10
    (-0.616, 0.054, 1.805),
    (1.955, 0.075, None),
    (-1.32, 0.133, 1.659),
    (-0.627, 0.007, None),
    (3.027, 0.148, 1.697),  # 15
    (-1.28, 1.37, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258980A/table-3")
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
