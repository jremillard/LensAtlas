"""Digital camera lens with the stop in front, 5 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.069231426, None),  # 1
    (44.530099, 0.74988524, 1.60342),
    (3.6015366, 1.8820225, 1.85544),
    (-10.775653, 0.8438336, None),
    (-4.0121198, 0.7499969, 1.76182),  # 5
    (14.319591, 0.72626772, None),
    (-7.5483354, 1.0981703, 1.6595),
    (-4.3839072, 0.049998691, None),
    (52.604912, 1.5, 1.6405),
    (-8.4658891, 8.0506766, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6282033B1/table-2")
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
