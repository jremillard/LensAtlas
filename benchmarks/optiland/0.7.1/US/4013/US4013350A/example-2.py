"""Wide-angle lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (365.854, 46.49, 1.48749),  # 1
    (1140.959, 1.08, None),
    (174.465, 9.73, 1.834),
    (94.271, 36.93, None),
    (186.957, 8.65, 1.618),  # 5
    (91.877, 36.07, None),
    (236.259, 8.65, 1.618),
    (91.949, 22.87, None),
    (INF, 8.11, 1.5168),
    (INF, 22.87, None),  # 10
    (219.886, 82.5, 1.80518),
    (-253.545, 25.24, None),
    (578.573, 39.79, 1.64),
    (-108.865, 6.49, 1.84666),
    (252.722, 10.96, None),  # 15
    (-479.719, 18.71, 1.48749),
    (-123.94, 0.54, None),
    (-4178.124, 15.78, 1.57135),
    (-206.188, 1.08, None),
    (540.043, 16.44, 1.53172),  # 20
    (-468.648, 198.906, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4013350A/example-2")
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
