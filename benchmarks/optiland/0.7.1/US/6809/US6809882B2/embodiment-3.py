"""Zoom lens, 10 elements, 2.29 to 4.59 mm, f/1.45 to 1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.11  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (15.01, 4.89, 3.49, -0.002625325),
    2: (5.93, 3.26, 5.12, -0.00229703),
    3: (2.21, 1.63, 6.76, -0.01617866),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (20.89, 1.05, 1.7725),  # 1
        (7.17, 3.19, None),
        (36.93, 1.97, 1.7725),
        (8.45, 2.23, None),
        (-9.6, 0.93, 1.71736),  # 5
        (13.64, 0.47, None),
        (16.7, 2.54, 1.84665),
        (-14.69, d8, None),
        (INF, d9, None),
        (18.56, 1.84, 1.80439),  # 10
        (-60.26, 1.97, None),
        (8.55, 2.76, 1.62041),
        (-48.53, 0.39, None),
        (-17.74, 2.98, 1.84665),
        (7.27, 0.39, None),  # 15
        (13.93, 1.8, 1.62041),
        (-17.8, 0.18, None),
        (20.52, 1.93, 1.69679),
        (-17.92, d19, None),
        (INF, 3.32, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809882B2/embodiment-3")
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
