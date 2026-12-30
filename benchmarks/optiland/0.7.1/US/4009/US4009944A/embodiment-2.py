"""Camera lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (245.33, 16.35, 1.804),  # 1
    (605.14, 0.41, None),
    (104.88, 6.13, 1.713),
    (46.64, 27.15, None),
    (152.1, 4.99, 1.7865),  # 5
    (58.76, 15.7, 1.71736),
    (123.89, 0.98, None),
    (73.6, 4.82, 1.7859),
    (52.07, 17.75, None),
    (142.49, 49.56, 1.757),  # 10
    (-50.46, 6.13, 1.54869),
    (-168.46, 7.48, None),
    (-142.49, 7.36, 1.80518),
    (188.98, 8.63, None),
    (-458.37, 14.84, 1.618),  # 15
    (-82.77, 0.74, None),
    (690.6, 19.05, 1.56873),
    (-121.91, 159.735753, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4009944A/embodiment-2")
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
