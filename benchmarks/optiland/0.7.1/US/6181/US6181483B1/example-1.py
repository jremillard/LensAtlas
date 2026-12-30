"""Wide-angle lens, 10 elements, 2.85 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.14  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.09, 1.2, 1.72342),  # 1
    (9.143, 4.07, None),
    (79.407, 1.0, 1.66672),
    (10.81, 5.75, None),
    (28.34, 3.68, 1.80518),  # 5
    (-19.276, 0.1, None),
    (46.052, 1.0, 1.835),
    (7.711, 11.29, None),
    (49.022, 1.0, 1.84666),
    (-80.529, 3.65, None),  # 10
    (INF, 1.5, None),
    (-43.25, 1.19, 1.835),
    (8.04, 0.95, None),
    (11.367, 3.32, 1.69895),
    (-12.899, 1.82, None),  # 15
    (66.169, 1.0, 1.84666),
    (7.424, 3.14, 1.48749),
    (-16.969, 0.1, None),
    (27.316, 4.73, 1.5168),
    (-10.076, 4.74, None),  # 20
    (INF, 12.8, 1.70154),
    (INF, 3.55, 1.5168),
    (INF, 0.007864, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181483B1/example-1")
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
print(json.dumps(out))
