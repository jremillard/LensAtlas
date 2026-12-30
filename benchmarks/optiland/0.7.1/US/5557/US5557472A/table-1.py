"""Camera lens, 8 elements, 12.3 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.62  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.238, 6.1, 1.834),  # 1
    (-671.565, 0.39, None),
    (60.867, 1.9, 1.51762),
    (38.279, 1.38, None),
    (-531.905, 1.5, 1.5),  # 5
    (8.193, 5.54, None),
    (-7.297, 2.27, 1.84666),
    (-11.221, 3.18, None),
    (-80.165, 4.46, 1.84666),
    (18.391, 7.55, 1.77249),  # 10
    (-20.71, 0.1, None),
    (27.669, 5.64, 1.51634),
    (-40.774, 0.22, None),
    (15.717, 5.86, 1.7725),
    (44.354, 5.92, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, 0.003717, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557472A/table-1")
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
