"""Zoom lens, 12 elements, 27.58 to 55.16 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d14, d21
    1: (1.883, 20.201, 7.924, 31.5302),
    2: (21.883, 0.201, 7.924, 31.52948),
}


def rows(d4, d11, d14, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-603.246, 1.0, 1.48749),  # 1
        (511.065, 3.41, None),
        (-60.631, 1.0, 1.48749),
        (38.04, d4, None),
        (49.976, 4.392, 1.62041),  # 5
        (-28.891, 1.0, 1.80518),
        (-48.422, 0.1, None),
        (41.362, 3.011, 1.6779),
        (-78.774, 0.1, None),
        (-101.821, 1.0, 1.6),  # 10
        (101.821, d11, None),
        (-51.947, 1.0, 1.5168),
        (29.913, 1.0, 1.80518),
        (35.461, d14, None),
        (21.568, 1.7, 1.71736),  # 15
        (-104.537, 4.7, None),
        (-18.935, 1.0, 1.74),
        (24.78, 1.0, None),
        (113.116, 1.0, 1.80518),
        (33.196, 4.0, 1.6935),  # 20
        (-15.46, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4054371A/table-8")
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
print(json.dumps(out))
