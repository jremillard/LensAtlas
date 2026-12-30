"""Camera lens, 17 elements, 5.1 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.26  # no value depends on it

ROWS = [  # radius, thickness, index
    (50.806, 2.0, 1.74319),  # 1
    (23.515, 7.32, None),
    (50.506, 1.9, 1.804),
    (22.567, 7.0, None),
    (133.395, 1.8, 1.72915),  # 5
    (34.394, 5.72, None),
    (155.694, 10.38, 1.497),
    (-31.152, 7.0, None),
    (-3948.57, 6.44, 1.48749),
    (-28.97, 0.2, None),  # 10
    (-897.003, 1.7, 1.88299),
    (29.996, 4.41, None),
    (94.999, 4.0, 1.80517),
    (-25.28, 2.0, 1.7725),
    (41.209, 31.5, None),  # 15
    (87.191, 2.0, 1.72915),
    (10.999, 5.24, 1.64769),
    (-82.613, 5.4, None),
    (INF, 6.0, None),
    (-20.282, 3.0, 1.816),  # 20
    (-164.376, 0.2, None),
    (42.223, 6.11, 1.51633),
    (-30.711, 8.0, None),
    (-424.839, 1.3, 1.88299),
    (33.33, 7.08, 1.497),  # 25
    (-28.278, 1.0, None),
    (96.119, 1.3, 1.88299),
    (22.607, 5.71, 1.48749),
    (-63.887, 0.12, None),
    (27.654, 4.89, 1.48749),  # 30
    (-65.16, 0.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.5168),
    (INF, 9.62, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791765B2/embodiment-1")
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[30:-1])
print(json.dumps(out))
