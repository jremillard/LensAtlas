"""Camera lens, 17 elements, 8.49 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.42  # no value depends on it

ROWS = [  # radius, thickness, index
    (53.25, 2.0, 1.8348),  # 1
    (26.95, 5.33, None),
    (71.99, 1.9, 1.804),
    (39.18, 3.75, None),
    (2099.74, 1.8, 1.80609),  # 5
    (84.46, 4.19, None),
    (-103.98, 4.81, 1.80439),
    (-37.24, 7.0, None),
    (-558.12, 2.09, 1.497),
    (29.6, 8.78, None),  # 10
    (-335.02, 7.55, 1.54814),
    (-16.11, 1.57, 1.497),
    (-79.17, 23.87, None),
    (-31.17, 1.67, 1.8348),
    (22.37, 6.26, 1.6727),  # 15
    (-34.98, 8.16, None),
    (INF, 23.31, None),
    (79.96, 8.72, 1.48749),
    (-49.51, 0.96, None),
    (207.36, 1.9, 1.88299),  # 20
    (35.63, 7.07, 1.497),
    (-96.13, 1.0, None),
    (103.08, 1.9, 1.88299),
    (38.77, 6.08, 1.497),
    (-104.45, 0.12, None),  # 25
    (35.85, 5.9, 1.497),
    (-234.14, 5.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.5168),
    (INF, 5.355565, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747815B2/embodiment-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
