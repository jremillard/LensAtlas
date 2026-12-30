"""Camera lens, 7 elements, 22.1 mm, f/7.4. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (INF, 1.5702, 1.51633),  # 1
    (INF, 1.8842, None),
    (46.2712, 1.0112, 1.56883),
    (9.7664, 6.9715, None),
    (28.7363, 3.9191, 1.6968),  # 5
    (84.2432, 0.0628, None),
    (19.4234, 1.3692, 1.61293),
    (48.0304, 0.0816, None),
    (14.9202, 4.5346, 1.62041),
    (-28.4261, 0.2889, None),  # 10
    (INF, 1.3189, None),
    (-18.4085, 0.5339, 1.66446),
    (9.7287, 1.0049, None),
    (99.3142, 0.5339, 1.58267),
    (7.7252, 3.2031, 1.6516),  # 15
    (-12.5801, 26.5812, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5001510A/embodiment-5")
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
