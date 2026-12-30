"""Camera lens, 9 elements, 35 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.6, 7.0, 1.487),  # 1
    (170.29, 0.3, None),
    (34.231, 2.985, 1.487),
    (11.567, 6.0, None),
    (67.235, 2.0, 1.569),  # 5
    (25.201, 6.171, None),
    (46.077, 3.2, 1.806),
    (-644.608, 7.931, None),
    (-34.424, 2.358, 1.762),
    (-829.911, 1.35, None),  # 10
    (-47.763, 4.832, 1.757),
    (-19.289, 4.7, None),
    (41.514, 3.0, 1.667),
    (35.544, 1.9, None),
    (64.725, 8.0, 1.717),  # 15
    (-22.414, 2.7, 1.805),
    (-56.648, 39.56, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3975090A/table-2")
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
