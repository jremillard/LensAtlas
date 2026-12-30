"""Telephoto lens, 16 elements, 779.9 mm, f/5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 6.0, 1.51633),  # 1
    (INF, 1.5, None),
    (202.538, 17.54, 1.43387),
    (-704.267, 17.33, None),
    (149.89, 15.83, 1.43387),  # 5
    (4124.923, 8.0, None),
    (-1173.087, 4.8, 1.816),
    (378.882, 49.4, None),
    (69.074, 12.07, 1.43387),
    (161.842, 0.15, None),  # 10
    (84.635, 5.5, 1.6968),
    (54.469, 93.13, None),
    (330.881, 2.6, 1.84666),
    (-121.723, 1.98, 1.834),
    (71.949, 31.99, None),  # 15
    (INF, 12.0, None),
    (83.527, 1.4, 1.84666),
    (42.483, 5.3, 1.51742),
    (-98.44, 1.93, None),
    (123.042, 3.87, 1.7495),  # 20
    (-63.148, 1.1, 1.72916),
    (84.43, 2.03, None),
    (-84.492, 1.1, 1.83481),
    (117.356, 1.75, None),
    (135.24, 3.8, 1.6398),  # 25
    (-120.129, 1.1, 1.713),
    (-275.296, 26.41, None),
    (180.067, 7.11, 1.51633),
    (-37.42, 1.0, 1.43875),
    (-1396.987, 9.93, None),  # 30
    (INF, 2.65, 1.51633),
    (INF, 119.279625, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7538957B2/example-4")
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
