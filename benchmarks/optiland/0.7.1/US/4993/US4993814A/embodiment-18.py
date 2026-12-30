"""Zoom lens, 5 elements, 14.3 to 23 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.72  # no value depends on it

POSITIONS = {  # d2, d3, d9, d11
    1: (10.576, 6.212, 0.01, 14.00601),
    2: (6.835, 4.625, 1.596, 14.00708),
    3: (3.0, 1.1, 5.122, 14.00735),
}


def rows(d2, d3, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (53.446, 1.6, 1.58913),  # 1
        (12.659, d2, None),
        (INF, d3, None),
        (11.616, 2.7, 1.85026),
        (-29.135, 2.0, None),  # 5
        (-9.636, 2.4, 1.84666),
        (11.625, 1.1, None),
        (39.921, 3.0, 1.7545),
        (-8.746, d9, None),
        (INF, 8.0, 1.5168),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-18")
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
