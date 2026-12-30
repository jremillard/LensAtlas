"""Camera lens for looking at the measured surface, F/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-7.282, 5.655, 1.8467),  # 1
    (-8.416, 0.2, None),
    (-16.951, 4.653, 1.7995),
    (-13.783, 0.2, None),
    (-61.743, 4.252, 1.834),  # 5
    (-28.714, 0.2, None),
    (104.609, 4.19, 1.834),
    (-119.381, 5.0, None),
    (INF, 5.0, None),
    (INF, 25.0, None),  # 10
    (61.579, 3.342, 1.5163),
    (-32.022, 3.293, None),
    (20.18, 4.666, 1.5163),
    (178.183, 0.208, None),
    (9.724, 3.515, 1.5163),  # 15
    (13.676, 10.13, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298240B2/example-2-camera")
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
