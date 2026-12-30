"""Zoom lens, 13 elements, 71 to 149.1 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d23
    1: (2.05, 23.63, 7.41, 36.524041),
    2: (15.47, 14.61, 3.01, 36.531042),
    3: (25.06, 1.08, 6.95, 36.527623),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (73.99, 2.4, 1.84666),  # 1
        (45.8, 7.0, 1.61117),
        (-916.83, 0.15, None),
        (91.45, 4.0, 1.54771),
        (611.6, d5, None),  # 5
        (-212.28, 1.5, 1.7725),
        (35.9, 4.69, None),
        (-41.94, 1.5, 1.61484),
        (40.68, 3.3, 1.84666),
        (-603.21, d10, None),  # 10
        (110.53, 5.1, 1.54739),
        (-27.63, 1.5, 1.80518),
        (-49.24, d13, None),
        (35.84, 4.0, 1.48749),
        (132.29, 0.15, None),  # 15
        (40.36, 2.5, 1.49831),
        (78.92, 0.7, None),
        (109.87, 1.6, 1.80518),
        (68.63, 42.92, None),
        (-18.77, 1.6, 1.717),  # 20
        (-37.74, 0.15, None),
        (99.87, 3.3, 1.58875),
        (-95.85, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4456341A/example-1")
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
