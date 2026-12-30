"""Zoom lens, 15 elements, 81.4 to 195 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d15, d27
    1: (1.54, 22.65, 15.0, 37.562313),
    2: (22.27, 14.25, 2.67, 37.548812),
    3: (35.34, 1.61, 2.24, 37.538803),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (117.9, 2.5, 1.68893),  # 1
        (59.0, 7.0, 1.497),
        (-422.96, 0.1, None),
        (84.54, 4.8, 1.48749),
        (-786.42, d5, None),  # 5
        (-278.4, 2.0, 1.713),
        (72.04, 1.82, None),
        (-243.18, 3.9, 1.80518),
        (-31.11, 1.5, 1.6968),
        (195.65, 2.35, None),  # 10
        (-54.57, 1.36, 1.6968),
        (249.92, d12, None),
        (150.69, 5.9, 1.618),
        (-31.34, 1.5, 1.7552),
        (-59.25, d15, None),  # 15
        (37.91, 3.82, 1.497),
        (181.54, 0.1, None),
        (44.34, 4.32, 1.56873),
        (118.75, 6.68, None),
        (-283.55, 1.5, 1.834),  # 20
        (111.9, 39.18, None),
        (95.61, 2.31, 1.60342),
        (-2764.08, 4.93, None),
        (-22.43, 1.5, 1.7725),
        (-102.51, 0.1, None),  # 25
        (78.11, 4.53, 1.60562),
        (-79.18, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4439017A/embodiment-3")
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
