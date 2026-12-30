"""Copying lens, 5 elements, 88.137 mm, f/7. Optiland 0.7.1.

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

POSITIONS = {  # d2, d8, d10
    1: (2.0, 2.0, 162.894829),
    2: (4.898, 4.898, 116.39417),
}


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-41.365, 2.397, 1.80518),  # 1
        (-71.166, d2, None),
        (16.973, 5.652, 1.72916),
        (14.41, 5.257, None),
        (41.756, 2.837, 1.6516),  # 5
        (-41.058, 5.257, None),
        (-14.526, 5.731, 1.72916),
        (-17.078, d8, None),
        (71.033, 2.949, 1.80518),
        (42.021, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735496A/example-10")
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
print(json.dumps(out))
