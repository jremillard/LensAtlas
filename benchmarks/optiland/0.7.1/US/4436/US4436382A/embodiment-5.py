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
    (2.1468, 0.4525, 1.497),  # 1
    (5.2116, 0.0048, None),
    (1.1169, 0.0606, 1.7725),
    (0.6812, 0.4525, None),
    (2.6585, 0.0485, 1.7725),  # 5
    (0.7222, 0.2141, None),
    (-135.7023, 0.0929, 1.6935),
    (-4.2585, 0.0048, None),
    (1.0891, 0.0485, 1.6583),
    (0.5965, 0.1616, None),  # 10
    (INF, 0.0485, 1.51633),
    (INF, 0.0202, None),
    (1.1589, 0.0404, 1.713),
    (0.5855, 0.4768, 1.64769),
    (-1.1048, 0.0808, None),  # 15
    (-2.1218, 0.4242, 1.72342),
    (-0.5189, 0.0485, 1.80518),
    (2.9188, 0.0404, None),
    (-2.8584, 0.1414, 1.61484),
    (-0.7817, 0.0048, None),  # 20
    (-18.9947, 0.1091, 1.60738),
    (-1.3529, 1.991205, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4436382A/embodiment-5")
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
