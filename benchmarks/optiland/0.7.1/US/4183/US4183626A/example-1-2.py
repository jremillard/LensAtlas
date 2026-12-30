"""Telephoto lens, 9 elements, 1000 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (618.814, 13.502, 1.6209),  # 1
    (1431.63, 0.45, None),
    (439.747, 20.253, 1.6425),
    (-933.589, 9.451, 1.6131),
    (751.991, 0.45, None),  # 5
    (348.385, 20.253, 1.6425),
    (-1172.248, 9.452, 1.6131),
    (552.375, 122.105, None),
    (-41955.367, 12.377, 1.691),
    (-294.407, 9.001, 1.65412),  # 10
    (220.165, 123.095, None),
    (-29230.328, 9.452, 1.62606),
    (286.063, 22.504, 1.7495),
    (-907.402, 577.361, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183626A/example-1-2")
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
