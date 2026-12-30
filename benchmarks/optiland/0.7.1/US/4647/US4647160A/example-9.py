"""Zoom lens, 13 elements, 100 to 282.8 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d21, d24
    1: (148.058, 12.651, 125.809026),
    2: (41.857, 76.983, 125.816737),
    3: (2.854, 143.79, 125.831902),
}


def rows(d10, d21, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (454.86, 17.61, 1.58913),  # 1
        (INF, 0.52, None),
        (258.52, 6.65, 1.804),
        (77.29, 30.08, None),
        (1060.71, 18.75, 1.63636),  # 5
        (-209.21, 1.72, None),
        (-181.99, 4.86, 1.816),
        (315.91, 6.32, None),
        (130.35, 10.2, 1.84666),
        (237.08, d10, None),  # 10
        (172.07, 12.4, 1.6516),
        (-2054.55, 8.41, None),
        (95.77, 13.37, 1.6516),
        (258.71, 0.52, None),
        (93.62, 13.89, 1.6516),  # 15
        (274.4, 4.03, None),
        (-15615.92, 11.78, 1.84666),
        (-311.75, 5.17, 1.80518),
        (59.55, 10.65, None),
        (376.39, 11.37, 1.7495),  # 20
        (-183.24, d21, None),
        (-157.12, 4.48, 1.816),
        (-2321.56, 13.89, 1.58144),
        (-128.98, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4647160A/example-9")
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
