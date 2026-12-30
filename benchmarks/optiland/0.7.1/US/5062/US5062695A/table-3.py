"""Zoom projection lens, 11 elements, 62.4 to 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d21, d23
    1: (0.66, 14.9, 31.9, -0.01052152),
    2: (11.53, 12.69, 23.25, 0.05964887),
    3: (22.4, 13.94, 11.12, 0.07899153),
}


def rows(d5, d15, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (20.66, 1.89, 1.6195),  # 1
        (38.49, 0.44, None),
        (-366.98, 1.68, 1.713),
        (28.81, 0.59, None),
        (INF, d5, None),  # 5
        (23.94, 6.16, 1.4931),
        (-83.35, 0.77, None),
        (28.37, 3.71, 1.4931),
        (215.76, 0.44, None),
        (25.52, 3.08, 1.4931),  # 10
        (103.54, 1.84, None),
        (-46.35, 5.45, 1.85),
        (20.32, 3.74, None),
        (49.2, 3.63, 1.6195),
        (-64.09, d15, None),  # 15
        (-18.76, 1.32, 1.7725),
        (206.65, 1.21, None),
        (-109.93, 3.63, 1.6129),
        (-67.29, 0.55, None),
        (83.23, 6.82, 1.6129),  # 20
        (-49.43, d21, None),
        (INF, 3.3, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5062695A/table-3")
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
