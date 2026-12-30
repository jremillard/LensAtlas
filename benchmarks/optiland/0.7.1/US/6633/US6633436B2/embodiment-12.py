"""Zoom lens for a projector, 11 elements, 28.72 to 34.16 mm, f/2 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d12, d14, d19, d29
    1: (10.89, 1.97, 3.66, 9.08, 0.43, 0.7465),
    2: (7.41, 1.61, 4.56, 8.75, 3.69, 0.7516),
    3: (4.78, 1.13, 5.41, 8.48, 6.22, 0.7566),
}


def rows(d6, d10, d12, d14, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (81.939, 3.56, 1.6968),  # 1
        (-184.657, 0.15, None),
        (59.099, 1.25, 1.497),
        (18.435, 6.76, None),
        (-37.784, 1.05, 1.60311),  # 5
        (-211.938, d6, None),
        (51.032, 2.58, 1.834),
        (-66.105, 1.36, None),
        (-26.535, 0.95, 1.59551),
        (-965.558, d10, None),  # 10
        (32.606, 3.49, 1.6968),
        (-46.656, d12, None),
        (57.031, 0.75, 1.59551),
        (18.369, d14, None),
        (-12.626, 1.2, 1.69895),  # 15
        (98.834, 6.67, 1.497),
        (-17.485, 0.15, None),
        (-93.906, 4.0, 1.6968),
        (-29.798, d19, None),
        (56.671, 4.66, 1.804),  # 20
        (-112.106, 12.0, None),
        (INF, 26.0, 1.51633),
        (INF, 0.0, None),
        (INF, 0.7, 1.76),
        (INF, 0.0, None),  # 25
        (INF, 0.2, 1.5),
        (INF, 0.0, None),
        (INF, 2.3, 1.49),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633436B2/embodiment-12")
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
