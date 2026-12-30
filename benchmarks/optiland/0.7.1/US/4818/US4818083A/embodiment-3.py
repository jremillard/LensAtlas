"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d24, d28
    1: (1.0, 31.38, 21.754, 3.0, 6.733341),
    2: (17.251, 15.129, 16.513, 8.241, 6.733062),
    3: (27.885, 4.495, 18.24, 6.513, 6.733507),
}


def rows(d6, d11, d18, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (123.7332, 1.5, 1.80518),  # 1
        (52.2449, 0.3, None),
        (56.2238, 7.2, 1.60311),
        (-161.1663, 0.15, None),
        (34.5295, 5.7, 1.60311),  # 5
        (114.2507, d6, None),
        (50.8351, 1.0, 1.834),
        (13.7931, 6.8, None),
        (-16.1577, 1.0, 1.6779),
        (22.2461, 3.7, 1.84666),  # 10
        (-161.9847, d11, None),
        (-1356.9084, 3.7, 1.834),
        (-44.0824, 1.0, None),
        (INF, 3.0, None),
        (41.3545, 4.5, 1.6968),  # 15
        (-136.6095, 1.3, None),
        (-51.0155, 1.1, 1.84666),
        (351.8015, d18, None),
        (71.3423, 1.2, 1.84666),
        (32.6618, 1.1, None),  # 20
        (51.4512, 5.9, 1.48749),
        (-33.916, 0.15, None),
        (25.4014, 5.1, 1.48749),
        (-375.764, d24, None),
        (INF, 14.0, 1.51633),  # 25
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-3")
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
