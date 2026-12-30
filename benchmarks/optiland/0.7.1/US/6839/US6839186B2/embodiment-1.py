"""Camera lens, 8 elements, 100 mm. Optiland 0.7.1.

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
    (119.31, 6.57, 1.618),  # 1
    (485.62, 0.65, None),
    (52.817, 12.13, 1.618),
    (156.4, 0.65, None),
    (53.877, 3.52, 1.805),  # 5
    (32.007, 11.67, 1.697),
    (61.614, 6.78, None),
    (243.47, 2.41, 1.593),
    (29.356, 65.6, None),
    (20.254, 10.85, 1.773),  # 10
    (-40.175, 2.26, 1.689),
    (24.872, 6.15, None),
    (INF, 5.09, 1.498),
    (INF, 0.03613073, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6839186B2/embodiment-1")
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
