"""Zoom lens, 7 elements, 10 to 20 mm, f/3.9 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (9.287, 4.862, 5.231, 1.160996),
    2: (4.96, 6.288, 8.133, 1.160451),
    3: (1.0, 4.096, 14.315, 1.160746),
}


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (157.2254, 1.0, 1.7725),  # 1
        (7.0727, 3.134, None),
        (9.3715, 1.9, 1.80518),
        (12.8371, d4, None),
        (INF, 0.2, None),  # 5
        (18.8495, 2.2, 1.788),
        (-16.8628, 0.2, None),
        (7.4023, 2.9961, 1.57309),
        (-9.8516, 2.9657, 1.80518),
        (5.5407, d10, None),  # 10
        (19.6049, 2.2, 1.56732),
        (-26.3728, d12, None),
        (69.5106, 1.2, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270863A/embodiment-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
