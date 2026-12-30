"""Projection lens, 14 elements, 28.8 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (64.353, 11.04, 1.6515969),  # 1
    (450.477, 0.2, None),
    (109.851, 4.25, 1.4969993),
    (33.228, 12.67, None),
    (-749.972, 3.049, 1.4969993),  # 5
    (38.802, 8.587, None),
    (-81.572, 2.475, 1.4969993),
    (49.162, 6.766, None),
    (-116.543, 5.728, 1.6515969),
    (-42.073, 37.978, None),  # 10
    (36.25, 5.768, 1.4874899),
    (-45.84, 0.2, None),
    (INF, 4.025, None),
    (-30.796, 1.581, 1.5182289),
    (31.905, 1.738, None),  # 15
    (29.252, 6.684, 1.45847),
    (-29.999, 6.035, None),
    (-22.799, 1.542, 1.5182289),
    (37.427, 2.296, None),
    (41.44, 7.235, 1.4969993),  # 20
    (-33.197, 2.716, None),
    (195.326, 4.728, 1.4969993),
    (-38.297, 4.542, None),
    (-26.966, 1.932, 1.5182289),
    (33.082, 3.348, None),  # 25
    (44.832, 6.784, 1.4969993),
    (-49.125, 10.478, None),
    (51.857, 4.536, 1.4969993),
    (-449.048, 7.66, None),
    (INF, 30.0, 1.5168),  # 30
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 1.7511, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
