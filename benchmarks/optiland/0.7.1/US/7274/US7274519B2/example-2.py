"""Zoom lens, 12 elements, 49.9 to 194 mm, f/4.3 to 6.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (0.5, 24.5, 38.852879),
    2: (32.1, 7.3, 53.783809),
    3: (37.5, 0.1, 64.808861),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (103.57, 1.0, 1.834),  # 1
        (48.61, 4.3, 1.497),
        (1418.47, 0.1, None),
        (65.58, 4.0, 1.4875),
        (-207.26, d5, None),  # 5
        (-229.99, 1.0, 1.651),
        (31.58, 3.2, None),
        (-26.72, 1.0, 1.6204),
        (34.92, 2.9, 1.7552),
        (-138.55, d10, None),  # 10
        (INF, 1.5, None),
        (60.75, 4.5, 1.5163),
        (-21.28, 1.0, 1.7552),
        (-49.38, 0.1, None),
        (24.43, 3.6, 1.4875),  # 15
        (441.1, 24.6, None),
        (51.3, 1.0, 1.651),
        (19.42, 3.0, 1.5814),
        (-95.28, 1.5, None),
        (-17.4, 1.5, 1.744),  # 20
        (-61.72, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7274519B2/example-2")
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
