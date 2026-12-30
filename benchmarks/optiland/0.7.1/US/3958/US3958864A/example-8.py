"""Camera lens, 9 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.27339, 0.063321, 1.62299),  # 1
    (0.79256, 0.401806, None),
    (-2.85344, 0.536455, 1.63854),
    (-1.68505, 0.003623, None),
    (0.84159, 0.064771, 1.744),  # 5
    (0.62461, 0.310465, None),
    (0.92793, 0.315917, 1.744),
    (-0.6926, 0.11246, 1.67003),
    (1.85739, 0.113875, None),
    (2.96048, 0.180268, 1.70181),  # 10
    (-1.86261, 0.125539, None),
    (-0.83832, 0.067324, 1.84666),
    (1.79315, 0.060112, None),
    (-3.02071, 0.106456, 1.713),
    (-0.84727, 0.026605, None),  # 15
    (-45.4622, 0.130335, 1.78831),
    (-1.163478, 1.259, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-8")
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
