"""Wide-angle lens, 8 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (191.326, 17.969, 1.62041),  # 1
    (547.293, 0.486, None),
    (95.726, 5.828, 1.62041),
    (36.788, 19.766, None),
    (95.916, 5.828, 1.6223),  # 5
    (36.788, 9.956, None),
    (122.554, 49.973, 1.71736),
    (-173.051, 9.082, None),
    (-150.478, 9.519, 1.74077),
    (-69.448, 0.534, None),  # 10
    (-148.526, 5.828, 1.80518),
    (75.776, 15.104, 1.51823),
    (-53.621, 1.845, None),
    (-183.221, 7.868, 1.79952),
    (-136.851, 180.031397, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4062622A/example-1")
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
