"""Camera lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (33.488, 8.48, 1.7725),  # 1
    (98.251, 3.81, None),
    (-156.093, 2.93, 1.84666),
    (92.62, 7.67, None),
    (61.88, 7.54, 1.72),  # 5
    (-140.099, 6.57, None),
    (-540.991, 5.87, 1.68402),
    (-256.861, 11.61, None),
    (-20.336, 3.52, 1.94514),
    (-56.175, 2.78, None),  # 10
    (-89.075, 10.77, 1.80518),
    (-42.499, 29.903547, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4390250A/embodiment-3")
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
