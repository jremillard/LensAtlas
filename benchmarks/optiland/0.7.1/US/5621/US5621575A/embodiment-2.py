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
    (55.486, 4.09, 1.6201),  # 1
    (31.245, 17.62, None),
    (50.979, 12.81, 1.805),
    (-202.59, 7.95, 1.80387),
    (84.09, 10.23, None),  # 5
    (135.488, 20.67, 1.805),
    (-39.788, 7.95, 1.55523),
    (131.528, 2.89, None),
    (-319.581, 7.39, 1.805),
    (-64.937, 13.27, None),  # 10
    (-31.439, 4.09, 1.805),
    (-51.739, 61.57, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5621575A/embodiment-2")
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
