"""Camera lens, 17 elements, 5.11 mm, f/1.55. Optiland 0.7.1.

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
    (55.538, 2.0, 1.74319),  # 1
    (27.343, 7.79, None),
    (54.534, 1.9, 1.804),
    (28.075, 7.16, None),
    (109.549, 1.8, 1.72915),  # 5
    (39.127, 7.5, None),
    (-960.816, 8.78, 1.497),
    (-34.883, 2.4, None),
    (-264.758, 19.25, 1.48749),
    (-31.924, 0.2, None),  # 10
    (-149.962, 1.7, 1.88299),
    (27.367, 4.41, None),
    (120.553, 14.71, 1.80517),
    (-19.708, 2.0, 1.7725),
    (101.355, 41.69, None),  # 15
    (39.612, 2.0, 1.72915),
    (13.903, 6.66, 1.5927),
    (1081.697, 5.4, None),
    (INF, 6.0, None),
    (-23.835, 3.0, 1.816),  # 20
    (-70.108, 0.2, None),
    (59.437, 11.58, 1.51633),
    (-28.56, 0.12, None),
    (-134.046, 1.3, 1.88299),
    (33.259, 8.0, 1.497),  # 25
    (-38.655, 1.0, None),
    (85.162, 1.3, 1.88299),
    (27.561, 7.5, 1.48749),
    (-66.793, 0.12, None),
    (30.953, 7.0, 1.48749),  # 30
    (-105.544, 0.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.5168),
    (INF, 9.62, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791765B2/embodiment-3")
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
