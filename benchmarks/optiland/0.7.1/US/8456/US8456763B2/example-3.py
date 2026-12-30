"""Wide-angle lens, 6 elements, 1.32 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.066  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.3271, 1.0, 1.729),  # 1
    (5.0598, 4.46, None),
    (-13.5272, 1.7, 1.729),
    (7.1221, 3.34, None),
    (-35.6168, 1.53, 1.847),  # 5
    (-10.6926, 13.46, None),
    (INF, 1.18, None),
    (11.9205, 0.99, 1.517),
    (-49.7611, 0.22, None),
    (8.0018, 2.73, 1.62),  # 10
    (-3.3597, 0.01, None),
    (-3.3579, 1.23, 1.847),
    (-7.4829, 1.5, None),
    (INF, 0.55, 1.517),
    (INF, 0.5, None),  # 15
    (INF, 0.3, 1.517),
    (INF, 3.292, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456763B2/example-3")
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
