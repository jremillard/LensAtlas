"""Zoom lens, 8 elements, 68.2 to 36 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15
    1: (1.9, 66.222507),
    2: (38.67, 46.10695),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (918.0, 3.5, 1.7495),  # 1
        (-159.54, 0.1, None),
        (-3589.0, 2.0, 1.757),
        (25.09, 9.26, None),
        (29.92, 3.5, 1.8082),  # 5
        (41.8, d6, None),
        (60.73, 3.0, 1.67),
        (-172.17, 0.15, None),
        (23.83, 6.3, 1.67),
        (-46.21, 1.5, 1.7495),  # 10
        (124.38, 4.01, None),
        (-97.16, 1.5, 1.8052),
        (22.64, 3.5, None),
        (261.9, 3.5, 1.7495),
        (-32.28, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198128A/embodiment-3")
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
