"""Zoom lens, 21 elements, 10 to 100 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 19  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d18, d38
    1: (2.377, 42.379, 3.288, 11.091873),
    2: (42.849, 2.017, 3.177, 11.083574),
}


def rows(d8, d15, d18, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (5175.0, 2.5, 1.81265),  # 1
        (103.1, 6.0, None),
        (5175.0, 7.64, 1.43496),
        (-115.35, 0.15, None),
        (88.5, 12.14, 1.49845),  # 5
        (-166.67, 0.15, None),
        (52.77, 8.73, 1.69979),
        (139.59, d8, None),
        (61.1, 1.0, 1.88814),
        (18.76, 3.8, None),  # 10
        (-63.98, 0.8, 1.80811),
        (82.33, 3.76, None),
        (-16.14, 0.8, 1.77621),
        (307.48, 3.2, 1.93306),
        (-28.88, d15, None),  # 15
        (-26.19, 0.9, 1.77621),
        (29.28, 3.7, 1.81265),
        (-786.13, d18, None),
        (-152.07, 5.58, 1.51356),
        (-27.28, 0.1, None),  # 20
        (3188.04, 8.16, 1.48915),
        (-25.19, 1.4, 1.88814),
        (-59.25, 0.1, None),
        (43.34, 7.56, 1.51356),
        (-115.35, 1.5, 1.80811),  # 25
        (316.78, 16.41, None),
        (71.33, 6.66, 1.48915),
        (-213.23, 0.15, None),
        (-8123.7, 1.5, 1.83932),
        (43.07, 11.72, 1.48915),  # 30
        (-62.54, 0.15, None),
        (91.45, 9.7, 1.51313),
        (-32.98, 1.4, 1.83932),
        (-83.22, 0.15, None),
        (61.24, 5.65, 1.48915),  # 35
        (-1251.93, 3.4, None),
        (INF, 55.5, 1.51825),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5097360A/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
