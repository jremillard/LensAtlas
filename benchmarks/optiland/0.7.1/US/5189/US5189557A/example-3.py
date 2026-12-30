"""Zoom lens, 18 elements, 36 to 342.08 mm, f/3.4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d32
    1: (1.82, 36.35, 3.77, 18.88, 12.55, 46.77312),
    2: (47.88, 14.16, 14.98, 7.67, 16.62, 64.90791),
    3: (71.82, 2.93, 20.51, 2.14, 1.95, 90.76475),
}


def rows(d5, d13, d19, d22, d29, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (151.212, 3.0, 1.834),  # 1
        (76.906, 9.0, 1.497),
        (-508.877, 0.2, None),
        (71.125, 6.8, 1.497),
        (496.196, d5, None),  # 5
        (245.904, 1.9, 1.83481),
        (29.199, 6.4, None),
        (-71.285, 1.5, 1.804),
        (101.524, 1.0, None),
        (50.586, 5.4, 1.84666),  # 10
        (-55.915, 0.5, None),
        (-49.789, 1.5, 1.804),
        (80.389, d13, None),
        (INF, 1.0, None),
        (112.769, 3.3, 1.60311),  # 15
        (-92.849, 0.2, None),
        (38.578, 5.2, 1.497),
        (-51.195, 1.5, 1.84666),
        (-448.31, d19, None),
        (-45.907, 1.5, 1.70154),  # 20
        (33.103, 3.8, 1.84666),
        (404.063, d22, None),
        (-252.843, 3.6, 1.53256),
        (-37.437, 0.2, None),
        (184.53, 3.5, 1.56444),  # 25
        (-90.121, 0.2, None),
        (53.324, 7.0, 1.51112),
        (-31.366, 1.8, 1.80518),
        (-1238.891, d29, None),
        (119.23, 3.2, 1.69895),  # 30
        (-51.835, 1.5, 1.804),
        (48.272, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189557A/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
