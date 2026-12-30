"""Endoscope objective, 7 elements, 1.07 to 0.926 mm, f/3.05 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.046  # no value depends on it

POSITIONS = {  # d10, d16, d18
    1: (0.2121, 0.0528, 0.001627),
    2: (0.1274, 0.1375, 0.00225),
    3: (0.0245, 0.2404, 0.00222),
}


def rows(d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (0.4206, 0.0758, 1.51633),  # 1
        (0.746, 0.0489, None),
        (0.4673, 0.1223, 1.51633),
        (INF, 0.0082, None),
        (INF, 0.5153, 1.84666),  # 5
        (INF, 0.0163, None),
        (-0.2218, 0.0285, 1.51633),
        (0.2218, 0.0285, None),
        (INF, 0.0408, 1.883),
        (INF, d10, None),  # 10
        (INF, 0.1321, 1.72916),
        (-0.2214, 0.0432, 1.84666),
        (-0.3261, 0.0122, None),
        (0.4444, 0.1623, 1.58913),
        (-0.2503, 0.0506, 1.84666),  # 15
        (-0.5626, d16, None),
        (INF, 0.0571, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4877314A/embodiment-7")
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
