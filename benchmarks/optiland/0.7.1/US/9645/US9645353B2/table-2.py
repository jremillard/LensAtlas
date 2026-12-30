"""Camera lens, 13 elements, 85.383 mm, f/1.835. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (73.9028, 5.364, 2.001),  # 1
    (566.6963, 1.819, None),
    (51.6297, 6.718, 1.437),
    (-561.2666, 1.5, 1.834),
    (105.4748, 3.174, None),  # 5
    (1023.6021, 1.5, 1.54814),
    (37.8688, 9.262, None),
    (37.2843, 4.583, 1.881),
    (103.0, 0.2, None),
    (65.6202, 1.3, 1.7552),  # 10
    (24.3217, 7.561, 1.497),
    (-1801.5179, 1.483, None),
    (344.5212, 1.2, 1.64769),
    (27.1594, 5.972, None),
    (INF, 1.2, None),  # 15
    (70.6898, 3.128, 1.83481),
    (-210.3942, 0.5, None),
    (-908.0358, 1.0, 1.83481),
    (71.4025, 5.895, None),
    (-27.6685, 1.0, 1.72825),  # 20
    (73.2794, 7.325, 1.91082),
    (-43.2675, 0.2, None),
    (1368.9942, 5.495, 2.001),
    (-69.0631, 45.502, None),
    (INF, 2.0, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645353B2/table-2")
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
