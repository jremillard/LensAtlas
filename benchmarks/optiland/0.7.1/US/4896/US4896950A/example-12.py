"""Zoom lens, 19 elements, 36 to 295 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d25, d33
    1: (2.27, 41.4, 5.78, 31.64, 73.28555),
    2: (39.89, 26.72, 34.59, 8.97, 73.3274),
    3: (64.98, 6.82, 53.8, 3.97, 73.40032),
}


def rows(d5, d14, d22, d25, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (163.92, 3.5, 1.72047),  # 1
        (77.08, 12.0, 1.497),
        (-297.09, 0.1, None),
        (62.79, 7.5, 1.497),
        (178.6, d5, None),  # 5
        (136.24, 1.7, 1.883),
        (24.1, 7.5, None),
        (-67.64, 2.8, 1.84666),
        (-47.25, 1.5, 1.883),
        (156.13, 1.2, None),  # 10
        (52.14, 4.5, 1.84666),
        (-54.7, 1.3, None),
        (-39.94, 1.6, 1.883),
        (552.72, d14, None),
        (INF, 0.0, None),  # 15
        (155.43, 4.0, 1.51633),
        (-169.05, 0.1, None),
        (251.08, 4.0, 1.51633),
        (-64.76, 0.1, None),
        (84.63, 6.0, 1.55963),  # 20
        (-51.38, 1.6, 1.80518),
        (-407.87, d22, None),
        (-103.91, 5.0, 1.80518),
        (-25.45, 1.5, 1.883),
        (266.57, d25, None),  # 25
        (433.02, 1.8, 1.72825),
        (91.39, 9.0, 1.618),
        (-50.79, 0.1, None),
        (101.29, 5.0, 1.51633),
        (-173.33, 10.0, None),  # 30
        (-55.31, 2.2, 1.80518),
        (-121.28, 5.0, 1.49388),
        (-113.49, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4896950A/example-12")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
