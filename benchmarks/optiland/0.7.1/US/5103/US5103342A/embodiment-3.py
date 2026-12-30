"""Lithography lens, two times smaller, 30.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (18.91552, 2.292062, 1.744),  # 1
    (-381.41801, 2.233704, None),
    (12.2896, 2.223651, 1.744),
    (-98.01945, 0.097696, None),
    (-65.59137, 3.888889, 1.7552),  # 5
    (7.9212, 0.28315, None),
    (INF, 2.040326, None),
    (INF, 0.972222, 1.78472),
    (-84.49344, 0.444444, 1.788),
    (INF, 4.409125, None),  # 10
    (-5.99319, 3.712611, 1.7552),
    (-86.28751, 0.048162, None),
    (-71.18235, 2.143318, 1.6935),
    (-10.94487, 0.027778, None),
    (-226.45067, 1.809814, 1.744),  # 15
    (-17.83232, 0.339249, None),
    (41.06543, 3.888889, 1.744),
    (-86.74715, 17.7977, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5103342A/embodiment-3")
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
out["iod"] = None  # this program cannot calculate it
print(json.dumps(out))
