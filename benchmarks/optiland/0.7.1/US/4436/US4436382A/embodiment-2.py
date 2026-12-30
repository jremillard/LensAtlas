"""Wide-angle lens, 11 elements, 1 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.8049, 0.3838, 1.48749),  # 1
    (4.7677, 0.0048, None),
    (0.9694, 0.0606, 1.788),
    (0.6688, 0.3717, None),
    (2.8333, 0.0485, 1.788),  # 5
    (0.7392, 0.2424, None),
    (-168.352, 0.1212, 1.72916),
    (-5.0737, 0.0048, None),
    (1.0862, 0.0485, 1.6425),
    (0.5335, 0.202, None),  # 10
    (INF, 0.0485, 1.51633),
    (INF, 0.0202, None),
    (1.1477, 0.0404, 1.72),
    (0.5962, 0.4444, 1.64769),
    (-1.0896, 0.0808, None),  # 15
    (-2.1998, 0.4242, 1.72342),
    (-0.5297, 0.0485, 1.80518),
    (2.5968, 0.0404, None),
    (-3.0715, 0.1414, 1.56965),
    (-0.7457, 0.0048, None),  # 20
    (-84.7385, 0.101, 1.60311),
    (-1.3623, 1.936664, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4436382A/embodiment-2")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)]))
print(json.dumps(out))
