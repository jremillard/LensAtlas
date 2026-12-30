"""Projection lens, 9 elements, 57 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (215.573, 7.4, 1.8052),  # 1
    (60.054, 19.873, None),
    (-86.116, 6.198, 1.7292),
    (214.588, 5.812, None),
    (-159.767, 25.0, 1.7174),  # 5
    (-97.046, 1.422, None),
    (233.759, 19.0, 1.7292),
    (-110.662, 133.385, None),
    (INF, 34.694, None),
    (119.584, 11.3, 1.8061),  # 10
    (52.245, 3.364, None),
    (192.641, 7.5, 1.5168),
    (-65.831, 12.288, None),
    (-37.013, 5.0, 1.5827),
    (293.564, 15.6, 1.497),  # 15
    (-48.182, 0.2, None),
    (181.597, 15.0, 1.497),
    (-65.785, 17.0, None),
    (INF, 116.5, 1.5168),
    (INF, 3.0, 1.5085),  # 20
    (INF, 0.3770602, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529040B2/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
