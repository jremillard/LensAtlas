"""Camera lens, 17 elements, 8.33 mm, f/1.44. Optiland 0.7.1.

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
    (42.74, 2.01, 1.8348),  # 1
    (25.95, 6.24, None),
    (98.48, 1.91, 1.804),
    (34.93, 4.04, None),
    (1581.61, 1.8, 1.80609),  # 5
    (66.98, 7.53, None),
    (-125.37, 4.86, 1.80439),
    (-35.98, 6.58, None),
    (164.54, 1.7, 1.497),
    (29.37, 6.51, None),  # 10
    (-4385.71, 8.17, 1.54814),
    (-16.22, 1.88, 1.497),
    (-115.13, 24.7, None),
    (-30.36, 1.8, 1.8348),
    (21.8, 6.12, 1.6727),  # 15
    (-39.81, 6.77, None),
    (INF, 22.0, None),
    (81.13, 8.35, 1.48749),
    (-47.34, 0.64, None),
    (165.62, 1.9, 1.88299),  # 20
    (35.11, 7.13, 1.497),
    (-98.31, 1.0, None),
    (89.92, 1.9, 1.88299),
    (36.91, 6.11, 1.497),
    (-123.2, 0.12, None),  # 25
    (35.97, 5.71, 1.497),
    (-221.23, 5.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.5168),
    (INF, 5.496132, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747815B2/embodiment-2")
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
