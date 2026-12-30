"""Endoscope objective, 10 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it
DISTANCE = 0.133724  # of the object

ROWS = [  # radius, thickness, index
    (INF, 2.006, 1.51633),  # 1
    (INF, 0.9168, None),
    (-3.4978, 0.6996, 1.72916),
    (-2.3121, 0.1337, None),
    (7.486, 1.1114, 1.497),  # 5
    (-4.8326, 0.403, None),
    (5.9694, 1.4327, 1.43389),
    (-3.2278, 0.4307, 1.64769),
    (-5.5916, 0.4042, None),
    (3.934, 1.2198, 1.497),  # 10
    (-5.3503, 0.4952, 1.74077),
    (9.0002, 1.1745, None),
    (-4.3317, 0.1855, 1.71736),
    (1.7362, 0.7429, 1.497),
    (14.1672, 0.1337, None),  # 15
    (2.0963, 1.1649, 1.7618),
    (-1.7501, 0.7362, 1.6935),
    (1.2259, 38.5559, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4721372A/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
