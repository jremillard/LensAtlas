"""Camera lens, 8 elements, 5.4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.27  # no value depends on it

ROWS = [  # radius, thickness, index
    (19.996, 0.8, 1.80235),  # 1
    (4.54, 1.8, None),
    (29.695, 1.8, 1.71736),
    (-14.523, 0.2, None),
    (-26.075, 1.0, 1.7725),  # 5
    (21.03, 4.6, None),
    (-18.988, 2.0, 1.51742),
    (-6.298, 2.0, None),
    (INF, 2.0, None),
    (-5.641, 2.5, 1.785),  # 10
    (-6.198, 0.2, None),
    (8.734, 2.3, 1.785),
    (-27.089, 0.7, None),
    (-8.736, 1.5, 1.84666),
    (12.261, 0.8, None),  # 15
    (370.62, 2.5, 1.7725),
    (-8.18, 1.0, None),
    (INF, 4.2, 1.51633),
    (INF, 6.901156, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5459615A/example-1")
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
