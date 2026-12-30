"""Zoom lens, 19 elements, 16 to 192 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d16, d19, d34
    1: (1.63, 71.05, 1.37, 25.4069),
    2: (45.3, 16.32, 12.43, 25.38564),
    3: (66.72, 5.96, 1.37, 25.38596),
}


def rows(d8, d16, d19, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (158.296, 11.5, 1.623),  # 1
        (2197.098, 0.2, None),
        (213.115, 3.0, 1.805),
        (85.546, 3.5, None),
        (89.756, 17.0, 1.623),  # 5
        (758.509, 0.2, None),
        (99.704, 9.0, 1.623),
        (316.846, d8, None),
        (429.751, 6.0, 1.805),
        (-78.647, 1.8, 1.697),  # 10
        (37.297, 4.8, None),
        (-223.383, 3.8, 1.805),
        (-62.115, 1.2, 1.697),
        (65.013, 4.6, None),
        (-36.284, 1.6, 1.62),  # 15
        (-469.412, d16, None),
        (-41.846, 0.8, 1.56),
        (40.239, 2.4, 1.548),
        (-753.479, d19, None),
        (196.376, 2.8, 1.516),  # 20
        (-64.862, 0.2, None),
        (77.367, 2.5, 1.516),
        (-171.623, 0.6, None),
        (1114.209, 2.5, 1.516),
        (-118.819, 0.2, None),  # 25
        (29.349, 18.0, 1.515),
        (-28.1, 1.8, 1.755),
        (1438.933, 10.8, None),
        (72.293, 1.8, 1.755),
        (18.709, 9.5, None),  # 30
        (63.955, 3.0, 1.541),
        (-200.489, 0.2, None),
        (32.745, 4.0, 1.541),
        (-59.973, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4113356A/embodiment-1")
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
