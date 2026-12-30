"""Camera lens, 8 elements, 100 mm, f/1.8. Optiland 0.7.1.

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
    (177.343, 4.13, 1.5714),  # 1
    (51.168, 34.85, None),
    (119.752, 29.05, 1.7725),
    (-68.46, 6.98, 1.6172),
    (-266.304, 0.33, None),  # 5
    (89.035, 7.96, 1.757),
    (111.312, 16.4, None),
    (-161.294, 11.38, 1.6398),
    (96.801, 8.42, None),
    (-259.252, 3.0, 1.8052),  # 10
    (105.488, 15.18, 1.7495),
    (-82.211, 0.33, None),
    (523.503, 8.08, 1.7856),
    (-190.489, 104.123036, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174886A/embodiment-3")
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
