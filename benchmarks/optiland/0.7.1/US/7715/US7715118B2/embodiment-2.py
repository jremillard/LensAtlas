"""Camera lens, 9 elements, 30.9 mm, f/2.88. Optiland 0.7.1.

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
    1: (1.0, 37.01065),
    2: (12.32, 37.011496),
    3: (23.64, 37.007836),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (33.912, 2.74, 1.80518),  # 1
        (59.633, 0.26, None),
        (30.134, 1.6, 1.7725),
        (11.406, 12.63, None),
        (42.9, 5.49, 1.72),  # 5
        (-13.9, 1.3, 1.53172),
        (1020.662, 9.35, None),
        (-28.995, 1.27, 1.80518),
        (52.842, 1.26, None),
        (-80.026, 2.96, 1.6968),  # 10
        (-22.49, 0.2, None),
        (50.63, 3.36, 1.7725),
        (-37.78, d13, None),
        (156.0, 1.2, 1.72),
        (32.2, 0.77, None),  # 15
        (51.0, 2.5, 1.53172),
        (-170.4, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715118B2/embodiment-2")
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
