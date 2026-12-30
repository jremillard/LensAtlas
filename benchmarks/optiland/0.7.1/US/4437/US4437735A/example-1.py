"""Wide-angle lens, 13 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (238.52, 24.42, 1.58913),  # 1
    (566.77, 0.73, None),
    (150.61, 7.81, 1.7859),
    (68.82, 27.35, None),
    (174.88, 5.86, 1.8061),  # 5
    (70.34, 16.6, None),
    (177.05, 16.11, 1.80518),
    (-1764.08, 6.35, None),
    (240.22, 4.88, 1.713),
    (79.25, 20.36, None),  # 10
    (178.37, 17.09, 1.7552),
    (-303.55, 36.53, 1.51633),
    (-86.89, 8.3, None),
    (1014.0, 41.02, 1.7725),
    (-69.82, 4.88, 1.7552),  # 15
    (230.52, 10.65, None),
    (-134.41, 4.88, 1.883),
    (159.19, 29.54, 1.48749),
    (-107.77, 0.73, None),
    (3555.27, 21.49, 1.6968),  # 20
    (-171.52, 0.73, None),
    (-5794.06, 20.02, 1.7725),
    (-221.47, 178.127469, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4437735A/example-1")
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
