"""Camera lens, 6 elements, 2.1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.11  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.0, 1.4, 1.5168),  # 1
    (5.0, 2.52, None),
    (-573.0, 0.8, 1.5168),
    (2.79, 3.04, None),
    (15.53, 1.49, 1.8348),  # 5
    (-13.09, 2.07, None),
    (INF, 0.16, None),
    (-8.37, 1.89, 1.755),
    (-5.26, 0.15, None),
    (5.98, 3.41, 1.713),  # 10
    (-2.99, 0.75, 1.9229),
    (-9.41, 2.92, None),
    (INF, 0.4, 1.5168),
    (INF, 0.25, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7580205B2/example-4")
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
