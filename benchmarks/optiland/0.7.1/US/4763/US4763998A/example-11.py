"""Zoom lens, 15 elements, 10.3 to 57 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d30
    1: (1.365, 23.0, 16.688, 4.497, 3.413194),
    2: (21.085, 3.28, 2.39, 18.795, 3.408183),
}


def rows(d5, d10, d11, d16, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (152.46, 2.25, 1.80518),  # 1
        (41.36, 8.8, 1.60311),
        (-85.05, 0.15, None),
        (30.41, 3.8, 1.62299),
        (60.91, d5, None),  # 5
        (203.44, 1.1, 1.6968),
        (18.43, 4.3, None),
        (-21.78, 1.0, 1.6968),
        (21.78, 3.2, 1.84666),
        (184.02, d10, None),  # 10
        (INF, d11, None),
        (-474.39, 3.3, 1.7495),
        (-33.26, 0.15, None),
        (39.4, 6.2, 1.62299),
        (-23.23, 1.18, 1.84666),  # 15
        (-52.34, d16, None),
        (-24.76, 1.2, 1.5927),
        (308.42, 0.24, None),
        (275.06, 3.4, 1.744),
        (-181.12, 10.0, None),  # 20
        (-149.24, 4.6, 1.72),
        (-28.86, 0.15, None),
        (73.25, 1.3, 1.84666),
        (19.7, 2.95, None),
        (65.08, 3.85, 1.64),  # 25
        (-40.45, 0.15, None),
        (19.32, 3.95, 1.60311),
        (218.42, 5.0, None),
        (INF, 5.5, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-11")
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
print(json.dumps(out))
