"""Zoom lens, 7 elements, 36 to 77.6 mm, f/4.1 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (31.1548, 48.2356),
    2: (15.4265, 59.313),
    3: (1.0417, 81.1517),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (54.504, 1.6, 1.79668),  # 1
        (20.584, 6.0, None),
        (-225.853, 1.5, 1.79668),
        (55.514, 2.5, None),
        (36.116, 3.5, 1.79504),  # 5
        (296.584, d6, None),
        (27.379, 3.1, 1.62041),
        (-94.233, 2.0, None),
        (20.546, 3.3, 1.58913),
        (628.497, 0.6, None),  # 10
        (-79.405, 5.0, 1.80384),
        (16.613, 6.9, None),
        (-330.303, 2.0, 1.62041),
        (-31.289, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539581A/example-4")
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
