"""Zoom projection lens, 7 elements, 23.4 to 44.8 mm, f/7 to 4.9. Optiland 0.7.1.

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
    1: (1.5, 27.5, -0.006205939),
    2: (7.1, 19.8, -0.01744846),
    3: (16.1, 13.6, -0.004867207),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-62.87, 1.0, 1.7856),  # 1
        (14.46, 1.0, None),
        (15.52, 2.0, 1.6734),
        (98.94, d4, None),
        (40.76, 2.2, 1.7883),  # 5
        (-75.79, 0.2, None),
        (10.26, 2.5, 1.6935),
        (41.1, 0.5, None),
        (-116.12, 2.0, 1.8052),
        (9.95, 2.0, None),  # 10
        (22.85, 5.0, 1.5657),
        (-16.6, 8.0, None),
        (-12.6, 1.4, 1.618),
        (-29.8, d14, None),
        (INF, 3.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5073015A/example-2")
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
