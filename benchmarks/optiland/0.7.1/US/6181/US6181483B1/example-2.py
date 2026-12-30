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
    (29.558, 1.2, 1.72342),  # 1
    (8.73, 4.89, None),
    (-49.927, 4.1, 1.66672),
    (12.834, 1.3, None),
    (20.72, 4.0, 1.80518),  # 5
    (-16.867, 0.1, None),
    (37.929, 1.0, 1.835),
    (7.419, 11.34, None),
    (-5017.163, 1.0, 1.84666),
    (-31.786, 3.62, None),  # 10
    (INF, 1.6, None),
    (-31.752, 1.23, 1.835),
    (9.127, 0.98, None),
    (12.195, 2.31, 1.69895),
    (-13.863, 2.88, None),  # 15
    (118.64, 1.0, 1.84666),
    (8.001, 3.17, 1.5168),
    (-15.413, 0.1, None),
    (20.961, 4.68, 1.5168),
    (-11.771, 4.88, None),  # 20
    (INF, 12.8, 1.70154),
    (INF, 3.55, 1.5168),
    (INF, -0.007711, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181483B1/example-2")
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
