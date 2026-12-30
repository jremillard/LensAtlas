"""Wide-angle lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (290.17, 19.9, 1.618),  # 1
    (891.67, 0.49, None),
    (119.8, 5.83, 1.741),
    (56.08, 19.47, None),
    (110.59, 5.87, 1.64),  # 5
    (61.82, 12.23, None),
    (126.08, 5.83, 1.64),
    (82.04, 19.85, None),
    (175.98, 59.81, 1.80518),
    (-304.6, 15.05, None),  # 10
    (1019.49, 18.88, 1.67),
    (-127.51, 0.49, None),
    (-305.85, 6.6, 1.80518),
    (160.93, 9.37, None),
    (1239.99, 5.87, 1.84666),  # 15
    (187.79, 24.47, 1.58313),
    (-113.12, 0.49, None),
    (-642.38, 12.19, 1.713),
    (-223.24, 0.49, None),
    (-1011.0, 10.83, 1.8061),  # 20
    (-324.47, 178.71761, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4150872A/example-1")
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
