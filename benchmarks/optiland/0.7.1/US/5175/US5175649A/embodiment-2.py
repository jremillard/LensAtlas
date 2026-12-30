"""Zoom lens, 7 elements, 10 to 20 mm, f/4 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (14.422, 7.096, 1.18328),
    2: (6.752, 10.225, 1.166511),
    3: (1.0, 14.918, 1.11478),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (33.9736, 1.0, 1.7725),  # 1
        (8.7883, 3.3864, None),
        (-19.3166, 1.0, 1.7725),
        (-45.3282, 0.4463, None),
        (18.6458, 1.9, 1.80518),  # 5
        (55.1394, d6, None),
        (INF, 0.2, None),
        (23.7703, 1.9, 1.757),
        (-23.9609, 0.2, None),
        (8.1363, 3.4137, 1.57309),  # 10
        (-15.226, 3.7917, 1.80518),
        (6.0181, 4.6489, None),
        (21.1582, 1.9, 1.7725),
        (-37.9616, d14, None),
        (INF, 0.6, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175649A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
