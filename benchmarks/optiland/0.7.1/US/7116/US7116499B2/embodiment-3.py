"""Wide-angle lens, 11 elements, 14.4 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.72  # no value depends on it

ROWS = [  # radius, thickness, index
    (48.486, 2.2, 1.7725),  # 1
    (22.701, 8.05, None),
    (69.096, 1.7, 1.7725),
    (27.862, 5.65, None),
    (239.414, 5.3, 1.7847),  # 5
    (-64.56, 7.99, None),
    (55.641, 1.44, 1.713),
    (22.697, 6.64, 1.51633),
    (-33.213, 0.11, None),
    (25.92, 1.0, 1.804),  # 10
    (9.065, 2.57, None),
    (29.862, 4.0, 1.7847),
    (-121.22, 1.62, None),
    (-14.49, 6.0, 1.48749),
    (-13.318, 4.84, None),  # 15
    (-32.744, 5.0, 1.7847),
    (40.203, 0.97, None),
    (139.711, 4.11, 1.497),
    (-15.419, 0.1, None),
    (103.826, 3.88, 1.48749),  # 20
    (-20.796, 36.152755, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116499B2/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
