"""Lithography lens, 1:1, 100 mm. Optiland 0.7.1.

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
    (26.64523, 5.233135, 1.62041),  # 1
    (-163.92645, 2.636136, None),
    (-79.94418, 2.93945, 1.52944),
    (19.50754, 2.78028, None),
    (32.21472, 1.466666, 1.51633),  # 5
    (18.4108, 0.388155, None),
    (18.17208, 3.192347, 1.497),
    (71.37663, 3.779585, None),
    (INF, 2.0, 1.58921),
    (-446.01349, 1.333333, 1.58913),  # 10
    (INF, 0.399439, None),
    (-88.65313, 2.713863, 1.497),
    (-19.13591, 0.453135, None),
    (-19.56262, 1.466666, 1.51633),
    (-35.45453, 2.305831, None),  # 15
    (-19.39756, 2.273398, 1.52944),
    (74.96778, 2.634602, None),
    (156.28138, 5.036366, 1.62041),
    (-25.61406, 176.682, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5103342A/embodiment-4")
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
