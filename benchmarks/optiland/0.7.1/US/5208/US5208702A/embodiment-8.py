"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2231, 1.883),  # 1
    (0.4993, 0.4462, None),
    (4.0957, 0.6842, 1.7725),
    (-0.944, 0.1983, None),
    (INF, 0.4958, None),  # 5
    (INF, 0.7437, 1.52),
    (INF, 0.3619, None),
    (2.4254, 0.6941, 1.58913),
    (-0.9856, 0.1785, 1.84666),
    (-5.4442, 0.4264, None),  # 10
    (2.4616, 0.3966, 1.7725),
    (INF, 0.9271, 1.54814),
    (INF, 0.1983, 1.52287),
    (INF, -0.108969, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-8")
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
