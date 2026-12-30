"""Photographic lens, 7 elements, 41.4 mm, f/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.9797, 3.0523, 1.6968),  # 1
    (49.9217, 1.651, None),
    (-43.5413, 1.177, 1.78472),
    (48.9441, 2.7464, None),
    (63.3544, 3.1692, 1.70154),  # 5
    (-33.4777, 0.3413, None),
    (INF, 2.3213, None),
    (-34.549, 1.6106, 1.883),
    (-8.6019, 0.2, None),
    (-7.96, 0.9386, 1.5927),  # 10
    (-42.9467, 1.525, None),
    (-10.2276, 1.0648, 1.7432),
    (-32.0486, 0.2143, None),
    (-83.898, 1.1, 1.834),
    (-29.0152, 25.20945, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708442A/embodiment-1-with-auxiliary-lens")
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
