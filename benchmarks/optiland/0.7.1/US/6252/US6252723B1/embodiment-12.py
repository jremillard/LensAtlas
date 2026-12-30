"""Camera lens, 5 elements, 1.21 to 1.48 mm, f/6.8 to 9.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.06  # no value depends on it

POSITIONS = {  # d7, d9, d17
    1: (0.1, 1.40581, 0.039658),
    2: (1.35581, 0.15, 0.088882),
}


def rows(d7, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.25, 1.883),  # 1
        (0.7403, 0.4194, None),
        (INF, 0.2, 1.52287),
        (INF, 0.05, None),
        (2.1275, 1.7387, 1.68893),  # 5
        (-1.3323, 0.05, None),
        (INF, d7, None),
        (282.6298, 0.2, 1.84666),
        (2.6319, d9, None),
        (4.5636, 0.8674, 1.883),  # 10
        (-1.756, 0.2, 1.84666),
        (-4.2149, 0.1, None),
        (INF, 0.62, 1.514),
        (INF, 1.212, None),
        (INF, 1.0, 1.51633),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-12")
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
out["ih_1"] = None  # this program cannot calculate it
print(json.dumps(out))
