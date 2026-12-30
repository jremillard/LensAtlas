"""Zoom lens, 6 elements, 10 to 15.45 mm, f/3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.5  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (0.602, 0.547, 1.827, 2.28447),
    2: (0.465, 1.307, 1.203, 2.28469),
    3: (0.602, 1.936, 0.438, 2.28245),
}


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.1641, None),  # 1
        (INF, 0.5469, 1.51633),
        (INF, 1.9141, None),
        (INF, 0.5469, 1.51633),
        (INF, 1.7501, None),  # 5
        (INF, 4.9221, 1.79952),
        (INF, d7, None),
        (4.939, 1.679, 1.51633),
        (13.8556, d9, None),
        (INF, 4.0798, 1.54869),  # 10
        (INF, 0.6563, None),
        (-4.7137, 0.4375, 1.883),
        (9.2885, d13, None),
        (INF, 1.6407, 1.6968),
        (-5.5242, 0.1094, None),  # 15
        (16.6803, 1.3672, 1.51633),
        (-146.5059, 0.1094, None),
        (5.3787, 2.1876, 1.6968),
        (INF, 0.5305, 1.84666),
        (9.5165, 1.2032, None),  # 20
        (INF, 3.5548, 1.54869),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874232A/embodiment-1")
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
