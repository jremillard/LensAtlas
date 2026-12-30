"""Camera lens, 7 elements, 100 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (63.61, 3.91, 1.51752),  # 1
    (30.374, 12.14, None),
    (43.268, 15.67, 1.73304),
    (-76.87, 10.87, 1.71321),
    (62.579, 9.79, None),  # 5
    (100.699, 20.33, 1.805),
    (-35.045, 2.17, 1.72218),
    (129.142, 2.11, None),
    (-979.184, 7.52, 1.805),
    (-53.75, 13.07, None),  # 10
    (-32.25, 3.91, 1.52),
    (-76.915, 59.99, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5621575A/embodiment-4")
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
