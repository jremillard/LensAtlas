"""Zoom lens, 15 elements, 8 to 64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (2.3617, 29.7663, 1.3468, 20.000039),
    2: (19.733, 8.055, 5.687, 19.9999),
    3: (29.339, 2.789, 1.347, 19.999874),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (85.4735, 1.87, 1.80518),  # 1
        (43.681, 12.7, 1.62041),
        (-277.9006, 0.15, None),
        (39.2589, 7.22, 1.62041),
        (120.0813, d5, None),  # 5
        (95.3684, 0.7, 1.72916),
        (14.9068, 5.5, None),
        (-21.3833, 0.7, 1.6968),
        (14.2396, 2.7, 1.84666),
        (47.8333, d10, None),  # 10
        (-16.6399, 1.2, 1.6968),
        (-41.6382, d12, None),
        (-335.6182, 3.2, 1.51454),
        (-23.9469, 0.1, None),
        (67.8923, 3.2, 1.51454),  # 15
        (-38.1862, 5.0, None),
        (INF, 2.0, None),
        (33.5096, 3.7618, 1.56873),
        (-204.098, 2.45, None),
        (-20.1993, 1.4443, 1.80518),  # 20
        (-66.5246, 3.5, None),
        (112.4502, 2.0593, 1.84666),
        (36.7424, 3.8, None),
        (-165.7742, 3.12, 1.48749),
        (-26.2172, 0.1, None),  # 25
        (73.7974, 4.14, 1.48749),
        (-29.3976, 0.15, None),
        (23.2052, 4.0, 1.48749),
        (332.8647, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629293A/embodiment-1")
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
