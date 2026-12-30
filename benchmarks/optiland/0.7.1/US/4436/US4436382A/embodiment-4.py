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
    (2.044, 0.4525, 1.497),  # 1
    (4.9265, 0.0048, None),
    (1.0532, 0.0606, 1.7725),
    (0.6741, 0.4525, None),
    (2.5695, 0.0485, 1.7725),  # 5
    (0.7388, 0.2141, None),
    (-63.9498, 0.0929, 1.6935),
    (-4.5088, 0.0048, None),
    (1.0581, 0.0485, 1.6583),
    (0.5869, 0.2303, None),  # 10
    (INF, 0.0485, 1.51633),
    (INF, 0.0202, None),
    (1.2239, 0.0404, 1.713),
    (0.5775, 0.4242, 1.64769),
    (-1.1416, 0.0808, None),  # 15
    (-2.1317, 0.4242, 1.72342),
    (-0.5082, 0.0485, 1.80518),
    (2.8444, 0.0404, None),
    (-2.8049, 0.1414, 1.61484),
    (-0.7913, 0.0048, None),  # 20
    (-48.2415, 0.1091, 1.60738),
    (-1.3529, 1.977904, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4436382A/embodiment-4")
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
