"""Camera lens for looking at the measured surface, F/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-6.517, 6.814, 1.8467),  # 1
    (-8.251, 0.2, None),
    (-22.577, 4.522, 1.7995),
    (-15.16, 0.2, None),
    (-334.497, 4.137, 1.834),  # 5
    (-38.094, 11.0, None),
    (INF, 20.0, None),
    (-331.277, 3.704, 1.5163),
    (-14.244, 0.2, None),
    (14.978, 3.948, 1.5163),  # 10
    (-134.19, 0.2, None),
    (6.779, 8.1067, 1.5163),
    (3.394, 1.54, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298240B2/example-1-camera")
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
out["fB"] = None  # this program cannot calculate it
print(json.dumps(out))
