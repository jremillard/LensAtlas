"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (55.874, 45.662991),
    2: (2.453, 65.629916),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (78.466, 2.5, 1.713),  # 1
        (28.534, 9.8, None),
        (-98.909, 1.8, 1.757),
        (71.192, 2.47, None),
        (56.254, 6.0, 1.8044),  # 5
        (-166.469, d6, None),
        (41.962, 4.0, 1.6228),
        (390.264, 0.1, None),
        (47.444, 4.0, 1.62041),
        (131.106, 3.5, None),  # 10
        (38.063, 7.5, 1.6223),
        (-54.587, 1.55, 1.7495),
        (92.907, 2.86, None),
        (-103.514, 1.53, 1.7552),
        (25.836, 4.76, None),  # 15
        (188.291, 4.5, 1.834),
        (-44.375, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4523813A/embodiment-2")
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
