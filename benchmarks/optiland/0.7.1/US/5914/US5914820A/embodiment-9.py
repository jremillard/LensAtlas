"""Zoom lens, 13 elements, 72.4 to 48.3 mm, f/3.14 to 2.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d16, d26
    1: (3.0, 28.502, 10.0, 17.512703),
    2: (14.015, 14.195, 18.0, 17.512309),
    3: (27.361, 2.5, 22.0, 17.512002),
}


def rows(d6, d11, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (76.274, 3.0, 1.67),  # 1
        (33.536, 12.0, None),
        (371.793, 2.5, 1.62041),
        (73.146, 0.1, None),
        (42.192, 8.0, 1.80518),  # 5
        (65.75, d6, None),
        (58.137, 2.0, 1.6398),
        (35.437, 2.0, None),
        (44.006, 10.0, 1.67),
        (-37.614, 2.0, 1.80518),  # 10
        (-71.104, d11, None),
        (60.641, 8.0, 1.80518),
        (-60.526, 2.0, 1.65446),
        (57.826, 8.0, None),
        (-79.015, 3.0, 1.7552),  # 15
        (68.547, d16, None),
        (-109.689, 3.0, 1.80518),
        (288.713, 1.5, None),
        (706.125, 13.5, 1.62041),
        (-47.094, 0.1, None),  # 20
        (144.481, 8.5, 1.62041),
        (-238.467, 0.1, None),
        (67.736, 9.0, 1.62041),
        (243.622, 5.0, None),
        (INF, 40.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-9")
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
