"""Camera lens, 9 elements, 34.15 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (1.0, 38.507501),
    2: (12.56, 38.506657),
    3: (24.1, 38.504012),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (29.624, 3.2, 1.80518),  # 1
        (51.745, 0.2, None),
        (26.745, 1.64, 1.7859),
        (11.186, 12.09, None),
        (41.624, 5.91, 1.7725),  # 5
        (-14.298, 1.3, 1.54814),
        (74.774, 8.82, None),
        (-24.755, 1.2, 1.7226),
        (63.11, 0.91, None),
        (-78.86, 3.11, 1.61999),  # 10
        (-18.95, 0.2, None),
        (45.226, 3.27, 1.741),
        (-45.226, d13, None),
        (-270.253, 1.2, 1.7725),
        (38.311, 0.5, None),  # 15
        (60.87, 2.85, 1.54814),
        (-60.87, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715118B2/embodiment-6")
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
print(json.dumps(out))
