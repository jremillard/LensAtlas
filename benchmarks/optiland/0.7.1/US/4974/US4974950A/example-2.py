"""Camera lens, 9 elements, 300 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (178.73, 5.0, 1.6968),  # 1
    (-321.53, 0.54, None),
    (-219.65, 3.0, 1.5927),
    (300.5, 0.12, None),
    (78.43, 4.0, 1.6968),  # 5
    (137.83, 101.07, None),
    (460.33, 2.0, 1.755),
    (52.52, 0.49, None),
    (64.37, 4.0, 1.53256),
    (-136.83, 0.09, None),  # 10
    (-431.69, 2.0, 1.755),
    (125.79, 6.17, None),
    (54.81, 3.0, 1.589),
    (178.98, 19.23, None),
    (-42.33, 2.0, 1.66892),  # 15
    (-278.26, 17.4, None),
    (73.9, 3.0, 1.589),
    (-1160.89, 75.359244, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974950A/example-2")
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
