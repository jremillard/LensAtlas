"""Zoom lens, 12 elements, 70 to 136 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d8, d18, d24
    1: (60.36, 5.86, 76.69078),
    2: (23.56, 4.16, 100.3621),
    3: (1.08, 1.02, 130.6202),
}


def rows(d8, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (168.33, 8.0, 1.72916),  # 1
        (-782.774, 0.2, None),
        (2715.789, 3.0, 1.834),
        (43.959, 13.29, None),
        (-208.971, 2.8, 1.60311),  # 5
        (185.614, 5.49, None),
        (84.033, 6.5, 1.80518),
        (775.489, d8, None),
        (95.906, 6.2, 1.7725),
        (-216.111, 0.2, None),  # 10
        (51.461, 8.45, 1.713),
        (124.383, 7.0, None),
        (-176.03, 12.42, 1.80518),
        (44.197, 4.7, None),
        (-1124.508, 4.0, 1.6516),  # 15
        (-179.493, 0.2, None),
        (175.463, 5.0, 1.62041),
        (-76.901, d18, None),
        (-373.767, 4.0, 1.59551),
        (-71.425, 0.2, None),  # 20
        (-102.632, 2.0, 1.816),
        (66.416, 1.2, None),
        (90.267, 4.5, 1.804),
        (-374.321, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198127A/example-2")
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
