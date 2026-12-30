"""Camera lens with a beam splitter behind it, 55 mm, f/1.92. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (33.79, 4.5, 1.78472),  # 1
    (130.283, 0.15, None),
    (21.458, 6.59, 1.60311),
    (349.306, 1.3, 1.78472),
    (14.989, 6.6, None),  # 5
    (INF, 6.4, None),
    (-15.134, 1.65, 1.72875),
    (-490.538, 5.6, 1.8061),
    (-20.316, 0.15, None),
    (246.577, 3.23, 1.8061),  # 10
    (-48.6843, 1.131, None),
    (-39.3435, 1.5, 1.78472),
    (107.0696, 1.3171, None),
    (INF, 14.0, 1.51633),
    (INF, 1.2, None),  # 15
    (-301.8584, 5.2, 1.7725),
    (-45.4806, 0.15, None),
    (-135.026, 5.0, 1.8061),
    (-46.1049, 38.21494, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4529286A/master-lens-with-attachment")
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
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)]))
print(json.dumps(out))
