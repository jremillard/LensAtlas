"""Zoom lens, 10 elements, 100 to 172.4 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d18
    1: (52.949, 35.086, 140.89591),
    2: (23.793, 20.404, 172.514745),
    3: (4.985, 12.23, 208.00455),
}


def rows(d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (386.686, 9.65, 1.72),  # 1
        (3321.006, 0.36, None),
        (296.696, 4.8, 1.7432),
        (59.314, 23.44, None),
        (-861.315, 4.44, 1.7859),  # 5
        (97.125, 6.93, None),
        (92.233, 15.07, 1.80518),
        (639.289, d8, None),
        (249.653, 17.77, 1.6968),
        (-77.316, 4.82, 1.80518),  # 10
        (-220.196, d11, None),
        (65.586, 23.1, 1.757),
        (INF, 6.58, None),
        (-123.679, 3.55, 1.61117),
        (68.257, 2.61, None),  # 15
        (235.15, 4.11, 1.834),
        (51.835, 12.07, 1.51633),
        (-65.742, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735493A/example-2")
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
