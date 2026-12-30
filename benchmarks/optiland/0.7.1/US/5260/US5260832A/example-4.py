"""Lithography lens for 365 nm, NA 0.42, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 26  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 25.014, 1.6665),  # 1
    (-540.172, 0.502, None),
    (314.013, 23.561, 1.53607),
    (-1052.536, 0.5, None),
    (141.696, 28.894, 1.6665),  # 5
    (250.725, 16.2, 1.62647),
    (82.055, 23.237, None),
    (-248.492, 9.743, 1.53607),
    (155.078, 42.165, None),
    (1411.311, 43.265, 1.53607),  # 10
    (-197.016, 0.72, None),
    (1887.223, 9.992, 1.53607),
    (128.923, 26.295, None),
    (-82.854, 29.985, 1.63595),
    (179.127, 52.329, 1.53607),  # 15
    (-153.936, 12.067, None),
    (-405.392, 21.223, 1.53607),
    (-236.191, 0.166, None),
    (487.323, 26.099, 1.53607),
    (-468.313, 39.652, None),  # 20
    (304.311, 33.362, 1.53607),
    (-716.692, 0.627, None),
    (230.393, 30.35, 1.53607),
    (-1013.566, 2.491, None),
    (129.171, 45.421, 1.53607),  # 25
    (-265.302, 10.087, 1.61936),
    (80.35, 46.038, None),
    (-127.941, 9.788, 1.62757),
    (151.523, 5.853, None),
    (409.679, 32.322, 1.53607),  # 30
    (-196.968, 3.703, None),
    (87.936, 49.116, 1.53607),
    (-552.433, 0.642, None),
    (88.909, 31.195, 1.53607),
    (INF, 3.982, None),  # 35
    (-171.383, 10.117, 1.66651),
    (INF, 19.762, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260832A/example-4")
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
