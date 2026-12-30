"""Zoom lens, 5 elements, 13.6 to 22.8 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d9, d11
    1: (13.716, 2.0, 8.641678),
    2: (8.421, 3.531, 8.64169),
    3: (1.2, 7.03, 8.643073),
}


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 1.5, 1.67),  # 1
        (18.611, d2, None),
        (8.291, 2.8, 1.7495),
        (-56.714, 2.0, None),
        (-8.94, 1.5, 1.80518),  # 5
        (7.768, 1.1, None),
        (15.592, 2.5, 1.77),
        (-8.712, 1.0, None),
        (INF, d9, None),
        (INF, 8.0, 1.5168),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-15")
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
