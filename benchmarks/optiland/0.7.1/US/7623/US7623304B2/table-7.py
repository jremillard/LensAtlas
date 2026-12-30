"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.021, 1.2, 1.84666),  # 1
    (14.422, 5.57, None),
    (4012.887, 3.35, 1.8061),
    (-44.639, 0.2, None),
    (-219.663, 1.2, 1.72916),  # 5
    (17.344, 2.65, None),
    (259.273, 2.1, 1.84666),
    (34.823, 6.41, None),
    (360.892, 4.77, 1.62004),
    (-33.216, 2.66, None),  # 10
    (-17.354, 5.18, 1.497),
    (-16.494, 3.46, None),
    (57.11, 4.0, 1.72825),
    (-135.771, 20.68, None),
    (-35.818, 1.2, 1.8042),  # 15
    (19.199, 4.96, 1.48749),
    (-31.024, 7.97, None),
    (45.447, 5.92, 1.497),
    (-26.734, 0.2, None),
    (43.045, 1.2, 1.8061),  # 20
    (16.228, 7.01, 1.48749),
    (-124.966, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.6429844, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-7")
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
