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
    (66.332, 10.816, 1.651597),  # 1
    (496.073, 0.2, None),
    (115.551, 5.092, 1.496999),
    (33.232, 12.819, None),
    (-371.754, 3.018, 1.496999),  # 5
    (41.485, 7.978, None),
    (-94.879, 2.477, 1.496999),
    (49.847, 6.788, None),
    (-109.702, 5.556, 1.651597),
    (-42.704, 37.314, None),  # 10
    (34.776, 7.252, 1.48749),
    (-45.757, 0.21, None),
    (INF, 4.111, None),
    (-29.032, 1.556, 1.518229),
    (31.2, 1.889, None),  # 15
    (30.047, 6.601, 1.48749),
    (-29.031, 5.907, None),
    (-22.825, 1.538, 1.518229),
    (36.027, 2.291, None),
    (39.665, 7.146, 1.496999),  # 20
    (-34.38, 2.494, None),
    (272.445, 4.498, 1.496999),
    (-38.27, 4.579, None),
    (-26.617, 1.921, 1.518229),
    (33.968, 3.405, None),  # 25
    (47.573, 6.586, 1.496999),
    (-49.138, 8.553, None),
    (53.125, 4.764, 1.496999),
    (-231.356, 7.66, None),
    (INF, 30.0, 1.5168),  # 30
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 1.7289, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/comparison-example-1")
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
