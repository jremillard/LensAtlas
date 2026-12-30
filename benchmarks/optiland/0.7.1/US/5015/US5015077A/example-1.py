"""Zoom projection lens for microfilm, 19.5 to 41.6 mm, 23 to 50 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.97  # no value depends on it
DISTANCE = 972.8  # of the object

POSITIONS = {  # d6, d9, d20, d24
    1: (1.97, 0.41, 12.58, 6.94),
    2: (8.57, 4.33, 5.63, 3.37),
    3: (13.16, 3.67, 0.56, 4.51),
}


def rows(d6, d9, d20, d24):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 2.24, 1.8074),  # 1
        (-13.55, 0.98, 1.4875),
        (24.12, 2.18, None),
        (-11.88, 0.98, 1.85),
        (-24.07, 0.49, None),  # 5
        (INF, d6, None),
        (95.13, 5.74, 1.618),
        (-11.95, 1.18, 1.8467),
        (-31.26, d9, None),
        (22.5, 4.89, 1.7569),  # 10
        (-126.06, 0.15, None),
        (20.0, 10.06, 1.4875),
        (-14.82, 1.28, 1.8467),
        (-23.48, 0.15, None),
        (-59.87, 1.31, 1.8467),  # 15
        (10.83, 0.93, None),
        (18.43, 4.01, 1.8467),
        (-25.07, 1.02, None),
        (-11.5, 0.98, 1.85),
        (158.91, d20, None),  # 20
        (193.32, 3.49, 1.8467),
        (-26.7, 0.15, None),
        (-84.2, 0.98, 1.85),
        (INF, d24, None),
        (INF, 3.0, 1.5168),  # 25
        (INF, 0.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015077A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
