"""Wide-angle lens, 6 elements, 2.68 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.13  # no value depends on it

ROWS = [  # radius, thickness, index
    (29.309734, 0.8, 1.772),  # 1
    (3.330613, 2.085, None),
    (6.02669, 0.75, 1.806),
    (3.270825, 0.859, None),
    (7.662442, 3.782, 1.847),  # 5
    (50.0, 1.222, None),
    (-37.872164, 1.907, 1.62),
    (-4.613304, 0.1, None),
    (INF, 0.1, None),
    (6.987373, 3.225, 1.697),  # 10
    (-3.448276, 0.01, None),
    (-3.448276, 1.605, 1.847),
    (-15.703776, 1.3, None),
    (INF, 0.15, 1.517),
    (INF, 0.5, None),  # 15
    (INF, 0.3, 1.517),
    (INF, 2.295, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456763B2/example-4")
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
