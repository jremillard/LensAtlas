"""Camera lens, 18 elements, 5.1 mm, f/1.55. Optiland 0.7.1.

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
    (65.431, 2.0, 1.88299),  # 1
    (28.335, 10.19, None),
    (84.69, 1.9, 1.816),
    (35.834, 8.69, None),
    (-354.748, 1.8, 1.816),  # 5
    (83.241, 2.2, None),
    (110.758, 10.77, 1.68893),
    (-45.664, 1.75, None),
    (246.532, 20.21, 1.45),
    (-37.692, 0.12, None),  # 10
    (1542.514, 1.7, 1.86645),
    (21.522, 3.58, None),
    (59.891, 12.01, 1.75942),
    (-92.732, 2.0, 1.63614),
    (24.463, 25.84, None),  # 15
    (97.604, 11.28, 1.72915),
    (16.858, 5.88, 1.5927),
    (-186.354, 5.4, None),
    (INF, 4.0, None),
    (INF, 4.0, 1.59551),  # 20
    (-23.664, 2.0, 1.58913),
    (INF, 11.65, None),
    (53.344, 7.17, 1.48749),
    (-36.579, 1.0, None),
    (-76.885, 2.0, 1.88299),  # 25
    (33.714, 8.0, 1.497),
    (-48.224, 1.0, None),
    (92.851, 2.0, 1.88299),
    (28.806, 7.0, 1.497),
    (-74.97, 0.12, None),  # 30
    (31.041, 7.5, 1.48749),
    (-93.158, 0.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.5168),
    (INF, 9.62, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791765B2/embodiment-2")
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[31:-1])
print(json.dumps(out))
