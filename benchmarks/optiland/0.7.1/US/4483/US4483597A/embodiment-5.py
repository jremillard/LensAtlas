"""Telephoto lens, 10 elements, 100 mm. Optiland 0.7.1.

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
    (75.4815, 6.0, 1.60311),  # 1
    (449.9478, 0.1948, None),
    (46.148, 7.8, 1.497),
    (-863.7624, 2.8, None),
    (-256.0298, 3.2, 1.68893),  # 5
    (66.045, 2.3992, None),
    (59.0703, 5.2, 1.497),
    (-275.9274, 12.7999, None),
    (-107.6214, 2.8, 1.68893),
    (-40.2998, 2.4, 1.51633),  # 10
    (105.0318, 2.8, None),
    (278.4266, 2.0, 1.51633),
    (32.7893, 15.2, None),
    (33.8541, 3.2, 1.734),
    (-103.6635, 1.2043, None),  # 15
    (-58.1818, 1.2, 1.58144),
    (26.2954, 1.2, None),
    (45.2421, 2.8, 1.734),
    (698.4416, 30.659469, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4483597A/embodiment-5")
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
