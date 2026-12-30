"""Camera lens, 10 elements, 8.24 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.255  # of the object

ROWS = [  # radius, thickness, index
    (43.537, 1.5, 1.804),  # 1
    (12.507, 4.2, None),
    (87.408, 4.33, 1.84666),
    (-40.49, 2.96, None),
    (39.135, 1.0, 1.816),  # 5
    (9.466, 5.28, None),
    (19.56, 1.0, 1.80518),
    (10.12, 6.55, 1.72),
    (-14.587, 8.12, None),
    (-7.375, 1.0, 1.6727),  # 10
    (266.274, 5.82, 1.7725),
    (-11.482, 0.1, None),
    (195.964, 1.0, 1.84666),
    (17.093, 1.09, None),
    (79.909, 3.34, 1.618),  # 15
    (-20.55, 0.1, None),
    (16.344, 4.25, 1.7725),
    (-140.307, 1.5, None),
    (INF, 0.75, 1.51633),
    (INF, 9.806909, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209300B2/embodiment-6")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
