"""Camera lens, 16 elements, 1 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.556584, 0.3611, 1.7725),  # 1
    (14.140638, 0.0278, None),
    (3.052426, 0.1, 1.618),
    (1.301315, 0.8444, None),
    (3.095693, 0.0833, 1.80809),  # 5
    (1.218814, 0.2866, None),
    (13.671105, 0.0833, 1.497),
    (1.678148, 0.7411, None),
    (18.86077, 0.5555, 1.8061),
    (-1.059748, 0.0833, 1.71736),  # 10
    (-8.377437, 0.0167, None),
    (16.673103, 0.2111, 1.84661),
    (-5.345223, 0.4244, None),
    (-2.508076, 0.0833, 1.83481),
    (2.508076, 0.3055, 1.84139),  # 15
    (-3.005263, 0.1305, None),
    (INF, 0.2411, None),
    (1.462289, 0.1389, 1.51633),
    (2.029938, 0.2795, None),
    (2.872447, 0.0833, 1.80518),  # 20
    (1.345336, 0.4, 1.497),
    (-5.805069, 0.0744, None),
    (2.145907, 0.0833, 1.80518),
    (1.454239, 0.0989, None),
    (2.828805, 0.5, 1.497),  # 25
    (-1.167795, 0.0833, 1.80518),
    (-2.751227, 0.0378, None),
    (27.543948, 0.2111, 1.72342),
    (-3.8583, 1.3888, None),
    (INF, 0.1278, 1.5168),  # 30
    (INF, 0.3709, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9389399B2/example-2")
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
