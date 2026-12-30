"""Zoom lens, 18 elements, 185 to 390 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d7, d12, d20, d32
    1: (2.33, 67.7, 10.61, 47.987266),
    2: (36.01, 31.02, 13.61, 47.890362),
    3: (73.04, 1.53, 6.07, 47.9042),
}


def rows(d7, d12, d20, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (260.0, 7.0, 1.48749),  # 1
        (-260.0, 0.1, None),
        (131.0, 8.8, 1.497),
        (-294.907, 1.09, None),
        (-289.338, 3.55, 1.7725),  # 5
        (112.942, 6.99, 1.48749),
        (INF, d7, None),
        (-550.0, 2.65, 1.618),
        (137.272, 5.31, None),
        (-92.741, 3.94, 1.80518),  # 10
        (-51.0, 2.45, 1.618),
        (762.0, d12, None),
        (900.0, 4.94, 1.618),
        (-100.422, 0.1, None),
        (93.72, 8.25, 1.6223),  # 15
        (-71.0, 2.5, 1.80518),
        (-263.618, 0.1, None),
        (50.501, 4.74, 1.618),
        (118.0, 2.47, 1.6668),
        (47.175, d20, None),  # 20
        (-150.0, 2.0, 1.7725),
        (93.0, 0.1, None),
        (44.1, 4.7, 1.63636),
        (166.607, 40.34, None),
        (696.315, 2.4, 1.83481),  # 25
        (32.889, 0.95, None),
        (37.3, 2.75, 1.64769),
        (-792.0, 40.94, None),
        (-35.75, 2.88, 1.83481),
        (-94.5, 0.87, None),  # 30
        (118.5, 3.75, 1.62588),
        (-118.5, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4345821A/example-2")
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
