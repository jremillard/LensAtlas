"""Zoom lens, 10 elements, 83.72 to 131.65 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d19
    1: (122.85, 216.0433),
    2: (87.48, 232.5073),
    3: (44.65, 263.4047),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (89.316, 3.0, 1.8),  # 1
        (48.437, 10.1, None),
        (192.132, 3.0, 1.8),
        (75.376, 8.56, None),
        (-287.895, 3.0, 1.799),  # 5
        (225.146, 2.66, None),
        (82.196, 11.17, 1.618),
        (-175.889, d8, None),
        (103.111, 13.48, 1.5),
        (-84.622, 6.25, None),  # 10
        (-51.016, 9.0, 1.641),
        (56.948, 22.23, 1.642),
        (-54.657, 0.2, None),
        (-64.669, 9.0, 1.799),
        (264.366, 3.66, None),  # 15
        (-321.759, 7.42, 1.571),
        (-77.232, 0.2, None),
        (-3050.969, 7.66, 1.657),
        (-102.696, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319495A/table-i")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
