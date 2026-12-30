"""Telephoto lens, 11 elements, 100 mm. Optiland 0.7.1.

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
    (53.6493, 9.8969, 1.497),  # 1
    (-233.4347, 0.2021, None),
    (50.309, 5.9794, 1.617),
    (192.5768, 3.0103, None),
    (-408.8411, 2.8866, 1.65412),  # 5
    (33.941, 2.8866, None),
    (41.2077, 5.6082, 1.497),
    (747.8051, 14.211, None),
    (-79.7637, 3.5052, 1.734),
    (-49.0299, 2.0619, 1.4645),  # 10
    (69.9918, 4.31, None),
    (626.3769, 3.299, 1.68893),
    (-40.7052, 1.6495, 1.51742),
    (30.5153, 18.122, None),
    (63.0751, 3.0928, 1.7725),  # 15
    (-44.3549, 1.2371, None),
    (-41.3072, 1.2371, 1.62004),
    (29.8059, 2.7629, 1.6779),
    (-231.6445, 1.6495, None),
    (INF, 1.0309, 1.51633),  # 20
    (INF, 30.99655, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4534626A/embodiment-4")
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
out["f_b"] = None  # this program cannot calculate it
out["f_c"] = None  # this program cannot calculate it
print(json.dumps(out))
