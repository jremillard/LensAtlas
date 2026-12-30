"""Camera lens, 8 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (145.126, 4.13, 1.5714),  # 1
    (46.336, 28.13, None),
    (102.114, 36.09, 1.7725),
    (-60.967, 10.26, 1.5714),
    (-555.989, 0.33, None),  # 5
    (101.782, 7.02, 1.7579),
    (114.881, 15.95, None),
    (-91.386, 5.0, 1.7006),
    (138.455, 6.24, None),
    (-138.077, 6.3, 1.7885),  # 10
    (-66.561, 0.33, None),
    (696.407, 3.0, 1.8052),
    (102.004, 14.48, 1.7883),
    (-111.541, 103.134943, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174886A/embodiment-1")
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
