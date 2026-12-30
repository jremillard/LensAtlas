"""Zoom projection lens, 7 elements, 23.5 to 44.8 mm, f/7 to 4.9. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14, d16
    1: (1.5, 24.4, -0.002791569),
    2: (6.3, 17.0, 0.08547752),
    3: (14.1, 11.2, -0.03593577),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-89.39, 1.0, 1.7856),  # 1
        (13.24, 1.0, None),
        (14.63, 2.0, 1.6733),
        (71.38, d4, None),
        (29.2, 2.2, 1.7883),  # 5
        (-71.67, 0.2, None),
        (10.02, 2.5, 1.6935),
        (41.18, 0.5, None),
        (-216.83, 2.0, 1.8051),
        (8.77, 2.0, None),  # 10
        (33.14, 5.0, 1.5656),
        (-14.79, 8.0, None),
        (-24.47, 1.4, 1.618),
        (87.91, d14, None),
        (INF, 3.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5073015A/example-4")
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
