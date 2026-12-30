"""Telephoto lens, 9 elements, 300 mm, f/5.6. Optiland 0.7.1.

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
    (99.479, 3.0, 1.72916),  # 1
    (284.343, 0.09, None),
    (80.594, 5.73, 1.65844),
    (-261.667, 0.55, None),
    (-256.555, 2.0, 1.72047),  # 5
    (91.048, 81.43, None),
    (153.938, 1.99, 1.755),
    (59.318, 0.7, None),
    (105.719, 3.0, 1.53256),
    (-74.627, 0.03, None),  # 10
    (-88.767, 2.0, 1.755),
    (145.415, 15.74, None),
    (77.361, 3.0, 1.757),
    (192.183, 22.49, None),
    (-48.198, 2.0, 1.58267),  # 15
    (-104.443, 5.34, None),
    (124.607, 3.0, 1.757),
    (1998.296, 103.116091, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974950A/example-6")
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
