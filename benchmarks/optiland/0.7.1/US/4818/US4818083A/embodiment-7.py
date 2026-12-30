"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d24, d28
    1: (1.0, 29.856, 20.227, 3.0, 6.800748),
    2: (18.238, 12.618, 17.009, 6.218, 6.800331),
    3: (29.856, 1.0, 20.933, 2.294, 6.801034),
}


def rows(d6, d11, d18, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (165.9365, 1.5, 1.80518),  # 1
        (53.4205, 0.3, None),
        (57.0057, 7.9, 1.60311),
        (-170.2011, 0.15, None),
        (39.4171, 5.5, 1.6968),  # 5
        (156.9904, d6, None),
        (46.4325, 1.0, 1.834),
        (13.9757, 6.0, None),
        (-18.4154, 1.0, 1.6779),
        (21.9302, 3.5, 1.84666),  # 10
        (-117.8717, d11, None),
        (296.3316, 3.5, 1.72),
        (-46.7165, 0.15, None),
        (34.5044, 2.8, 1.72),
        (89.5454, 2.9, None),  # 15
        (-41.4221, 1.1, 1.84666),
        (-99.0301, 1.5, None),
        (INF, d18, None),
        (-184.2482, 1.2, 1.84666),
        (33.338, 0.35, None),  # 20
        (39.5753, 5.6, 1.6968),
        (-33.5001, 0.15, None),
        (26.6392, 4.0, 1.6968),
        (703.8247, d24, None),
        (INF, 14.0, 1.51633),  # 25
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-7")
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
