"""Night vision lens, 10 elements, 161 mm, f/1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (272.963, 10.16, 1.55671),  # 1
    (1030.086, 0.5, None),
    (210.803, 26.47, 1.55671),
    (-327.874, 5.72, 1.75693),
    (586.144, 0.5, None),  # 5
    (159.834, 22.61, 1.59181),
    (-432.323, 5.72, 1.52944),
    (174.625, 144.02, None),
    (53.009, 9.91, 1.55671),
    (-145.273, 3.56, 1.75693),  # 10
    (-412.784, 1.22, None),
    (INF, 1.84, None),
    (INF, 3.0, 1.54739),
    (INF, 40.216, 1.69895),
    (INF, 2.03, None),  # 15
    (-148.23, 3.05, 1.80518),
    (96.946, 5.525912, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329024A/table-7")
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
