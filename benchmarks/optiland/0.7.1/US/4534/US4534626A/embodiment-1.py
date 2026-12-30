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
    (53.489, 8.6598, 1.497),  # 1
    (-253.977, 0.2021, None),
    (47.1587, 6.8041, 1.497),
    (372.5134, 3.0103, None),
    (-310.905, 2.8866, 1.65412),  # 5
    (34.3938, 2.8866, None),
    (42.6486, 5.6082, 1.618),
    (318.7505, 12.622, None),
    (-85.4181, 3.5052, 1.734),
    (-45.4995, 2.0619, 1.4645),  # 10
    (62.766, 4.991, None),
    (-1545.6106, 3.299, 1.68893),
    (-43.401, 1.6495, 1.50847),
    (28.0698, 17.684, None),
    (53.8086, 3.0928, 1.734),  # 15
    (-44.0473, 1.2371, None),
    (-41.2192, 1.2371, 1.62004),
    (28.2067, 2.7629, 1.6779),
    (-223.1966, 1.6495, None),
    (INF, 1.0309, 1.51633),  # 20
    (INF, 30.996, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4534626A/embodiment-1")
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
