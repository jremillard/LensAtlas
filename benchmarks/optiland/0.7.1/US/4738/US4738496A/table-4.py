"""Infrared camera lens, 100 mm F/0.7, 30 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (146.62, 11.9, 3.4477),  # 1
    (266.72, 9.3, None),
    (INF, 5.0, 1.4358),
    (77.66, 88.2, None),
    (100.84, 10.4, 3.4477),  # 5
    (142.54, 34.8, None),
    (151.52, 7.4, 3.4477),
    (410.47, 0.4, None),
    (473.67, 5.0, 1.4358),
    (113.31, 6.3, None),  # 10
    (INF, 5.0, 1.4358),
    (INF, 5.114612, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738496A/table-4")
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
